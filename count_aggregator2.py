box_counts = [5, 12, 20, 8, 15, 11]
total_apples = 0
large_boxes = 0
for counts in box_counts:
    total_apples += counts
    if counts > 10:
        large_boxes += 1
        print("total apples:", total_apples)
        print("large boxes counts:", large_boxes)

