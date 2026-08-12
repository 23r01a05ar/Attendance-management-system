"""CLCalculator domain service."""

from typing import List, Dict, Any
from src.core.constants import MAX_CL_PER_YEAR
from src.domain.entities.leave_record import LeaveRecord


def calculate_cl_balance(leave_records: List[LeaveRecord]) -> Dict[str, Any]:
    """Calculates CL usage, remaining balance, and LOP conversion.

    # ponytail: assumes caller filters leave_records to a single employee and calendar year. ceiling: Supports calculations for only one employee and one calendar year. trigger: Refactor only if batch processing or multi-year calculations are introduced. upgrade: Group leave records by employee and year before calculation.
    # Upgrade path: Group by employee_id and extract year from date_str if batch processing is needed.

    Args:
        leave_records: List of LeaveRecord entities for a single year.

    Returns:
        A dict containing:
            "used": int, CLs used (max MAX_CL_PER_YEAR)
            "remaining": int, CLs remaining
            "converted_to_lop": bool, True if any CL was auto-converted to LOP
            "lop_count": int, total LOP count from CL overflow or manual LOP
    """
    # Sort records chronologically to properly attribute CL vs LOP overflow
    sorted_records = sorted(leave_records, key=lambda r: r.date_str)

    used = 0
    lop_count = 0
    converted_to_lop = False

    for record in sorted_records:
        if record.leave_type == "CL":
            if used < MAX_CL_PER_YEAR:
                used += 1
            else:
                lop_count += 1
                converted_to_lop = True
        elif record.leave_type == "LOP":
            lop_count += 1

    remaining = max(0, MAX_CL_PER_YEAR - used)

    return {
        "used": used,
        "remaining": remaining,
        "converted_to_lop": converted_to_lop,
        "lop_count": lop_count,
    }
