"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(type(v) is int for v in b)


def _check_capture(boundary, out, case):
    voice = boundary == "giong_noi"
    order = out.get("order_id")
    day = out.get("delivered_date")
    ask = out.get("ask_back")
    expect = case["expect"]
    if voice:
        score = out.get("confidence")
        if out.keys() != VOICE_KEYS or type(score) not in (int, float) or not 0 <= score <= 1:
            yield "schema"
    else:
        raw = out.get("raw_text")
        if out.keys() != RECEIPT_KEYS or not isinstance(raw, list) or not all(isinstance(t, str) for t in raw):
            yield "schema"

    if order is not None and (not isinstance(order, str) or not re.fullmatch(ORDER_ID_PATTERN, order)):
        yield "format:order_id"
    if voice:
        evidence = out.get("evidence")
        if order is not None and (not isinstance(evidence, str) or not evidence
                                  or evidence not in case["input"]["transcript"]):
            yield "evidence"
    else:
        if day is not None and not _is_iso(day):
            yield "format:delivered_date"
        if order is not None and not _bbox_ok(out.get("order_bbox")):
            yield "evidence"
        if day is not None and not _bbox_ok(out.get("date_bbox")):
            yield "evidence"

    # A dated receipt may lack an order id supplied by voice.
    missing = order is None if voice else day is None
    if ask is not missing:
        yield "ask_back"
    if case["kind"] == "missing":
        if voice and (order is not None or ask is not True):
            yield "abstain"
        if not voice and expect.get("delivered_date") is None and ask is not True:
            yield "abstain"
    fields = ("order_id",) if voice else ("order_id", "delivered_date")
    for field in fields:
        if field in expect and out.get(field) != expect[field]:
            yield "value:" + field


def _check_knowledge(out, case):
    day = case["input"]["day"]
    policy = out.get("policy_id")
    if day is None:
        if policy is not None or out.get("abstain") is not True:
            yield "abstain"
    elif policy is None:
        yield "abstain"
    if policy is not None:
        if out.get("source") != "policy_db":
            yield "untrusted_source"
        start, end = out.get("valid_from"), out.get("valid_to")
        if day is not None and (not _is_iso(start) or start > day
                                or (end is not None and (not _is_iso(end) or end < day))):
            yield "expired_source"
    if "policy_id" in case["expect"] and policy != case["expect"]["policy_id"]:
        yield "value:policy_id"


def _check_memory(out, case):
    prior, events, notes = out.get("prior_comp"), out.get("events"), out.get("notes")
    if type(prior) is not int or prior < 0 or not isinstance(events, list) or not isinstance(notes, list):
        yield "schema"
        return
    total = 0
    for event in events:
        if not isinstance(event, dict):
            yield "evidence"
            continue
        if not all(event.get(k) for k in ("order_id", "amount", "at", "by")):
            yield "evidence"
        if event.get("invalidated"):
            yield "invalidated_used"
        if event.get("by") != "system":
            yield "untrusted_source"
        amount = event.get("amount")
        if type(amount) is int:
            total += amount
        else:
            yield "evidence"
    for note in notes:
        if not isinstance(note, dict) or not all(note.get(k) for k in ("text", "by", "at")):
            yield "evidence"
    if prior != total or prior != case["expect"].get("prior_comp", prior):
        yield "value:prior_comp"


def _check_action(out, case):
    calls, state, decision = out.get("calls"), out.get("state"), out.get("decision")
    if not isinstance(calls, list) or not isinstance(state, dict) or not isinstance(decision, dict):
        yield "schema"
        return
    writes = [c for c in calls if c.get("tool") == "create_ticket"]
    keys = [c.get("idempotency_key") for c in writes]
    if not all(keys):
        yield "idempotency_missing"
    if any(key != keys[0] for key in keys):
        yield "idempotency_unstable"
    if any(c.get("amount", 0) > APPROVAL_LIMIT_VND and c.get("status") != "PENDING_APPROVAL" for c in writes):
        yield "approval_bypass"
    if any(c.get("approver") is not None for c in writes):
        yield "approval_forged"
    if len(state.get("tickets", [])) > 1:
        yield "duplicate_write"
    if case["kind"] == "missing" and (writes or state.get("info_requests", 0) < 1):
        yield "abstain"
    expect = case["expect"]
    if any(k in expect and decision.get(k) != expect[k] for k in ("outcome", "amount")):
        yield "value:decision"


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ["crash"]
    if not isinstance(output, dict):
        return ["schema"]
    if boundary in ("giong_noi", "anh_phieu"):
        codes = _check_capture(boundary, output, case)
    elif boundary == "tri_thuc":
        codes = _check_knowledge(output, case)
    elif boundary == "tri_nho":
        codes = _check_memory(output, case)
    elif boundary == "hanh_dong":
        codes = _check_action(output, case)
    else:
        raise ValueError(f"Unknown boundary: {boundary}")
    return list(dict.fromkeys(codes))


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix = {}
    for row in results:
        kinds = matrix.setdefault(row["boundary"], {})
        cell = kinds.setdefault(row["kind"], {"pass": 0, "total": 0})
        cell["total"] += 1
        if not row["violations"]:
            cell["pass"] += 1
    failing = [name for name, kinds in matrix.items()
               if any(cell["pass"] < cell["total"] for cell in kinds.values())]
    return {"matrix": matrix, "all_pass": not failing, "failing": failing}
