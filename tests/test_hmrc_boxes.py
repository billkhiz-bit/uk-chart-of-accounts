"""Every HMRC box in the chart must exist on the form it names."""

import re
from pathlib import Path

from uk_coa import ChartOfAccounts, VatRate, __version__

# Boxes on HMRC's CT600 (form dated 04/26) that a nominal account can feed directly.
# To map an account to another box, find it on the current form first, then add it here.
CT600_BOXES = {145, 170, 190, 195, 205, 210, 305, 480, 528}
VAT_RETURN_BOXES = set(range(1, 10))


def _boxes(form: str) -> list[tuple[int, int]]:
    found = []
    for account in ChartOfAccounts():
        for part in (account.hmrc_box or "").split(";"):
            if part.strip().startswith(form + " "):
                found += [
                    (account.code, int(n)) for n in re.findall(r"Box (\d+)", part)
                ]
    return found


def test_ct600_boxes_exist_on_the_form():
    boxes = _boxes("CT600")
    assert boxes
    assert [b for b in boxes if b[1] not in CT600_BOXES] == []


def test_vat_return_boxes_exist_on_the_form():
    boxes = _boxes("VAT Return")
    assert boxes
    assert [b for b in boxes if b[1] not in VAT_RETURN_BOXES] == []


def test_boxes_named_in_descriptions_match():
    """A box quoted in a note must be a real one too."""
    for account in ChartOfAccounts():
        for n in re.findall(r"Box (\d+)", account.description or ""):
            assert int(n) in CT600_BOXES | VAT_RETURN_BOXES, account.code


def test_costs_dealt_with_in_the_computation_have_no_box():
    chart = ChartOfAccounts()
    added_back = (21, 31, 41, 51, 7403, 7404, 8000, 8001, 8002, 8003, 8004)
    trade_interest = (7900, 7903, 7904, 7907)
    for code in added_back + trade_interest:
        assert chart.get(code).hmrc_box is None, code


def test_property_and_rent_are_exempt_by_default():
    chart = ChartOfAccounts()
    assert (
        chart.get(10).vat == chart.get(11).vat == chart.get(7100).vat == VatRate.EXEMPT
    )


def test_version_matches_the_package():
    pyproject = (Path(__file__).parent.parent / "pyproject.toml").read_text(
        encoding="utf-8"
    )
    assert re.search(r'^version = "([^"]+)"', pyproject, re.M).group(1) == __version__
