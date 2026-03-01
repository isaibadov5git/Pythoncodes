def draw_pyramid(height, current_height=1):
    if current_height > height:
        return 0  # Base case: exit when the pyramid height is reached

    # Recursive case: print a row for the current height
    spaces = ' ' * (height - current_height)  # Spaces for alignment
    stars = '*' * (2 * current_height - 1)  # Asterisks for the current row
    print(spaces + stars)

    # Recursive call for the next row
    draw_pyramid(height, current_height + 1)

# Example usage
draw_pyramid(4)