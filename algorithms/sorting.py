def merge_sort(parcels):
    """Sort by earliest deadline, then highest priority."""
    if len(parcels) <= 1:
        return parcels
    middle = len(parcels) // 2
    left = merge_sort(parcels[:middle])
    right = merge_sort(parcels[middle:])
    return merge(left, right)


def merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        key_left = (left[i]["deadline"], -left[i]["priority"])
        key_right = (right[j]["deadline"], -right[j]["priority"])
        if key_left <= key_right:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
