def find_min_square_board_size(num_sheets: int, sheet_width: int, sheet_height: int) -> int:
    left, right = 1, max(sheet_width, sheet_height) * num_sheets
    while left < right:
        mid = (left + right) // 2
        sheets_fit = (mid // sheet_width) * (mid // sheet_height)
        if sheets_fit >= num_sheets:
            right = mid
        else:
            left = mid + 1
    return left



