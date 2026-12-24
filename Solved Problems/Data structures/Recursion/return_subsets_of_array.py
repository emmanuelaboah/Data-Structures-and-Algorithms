"""Enumerate subsets by position, preserving the original element order."""


def subsets(arr):
    return return_subsets(arr, 0)


def return_subsets(arr, idx):
    if idx >= len(arr):
        return [[]]
    suffixes = return_subsets(arr, idx + 1)
    return suffixes + [[arr[idx], *suffix] for suffix in suffixes]


if __name__ == "__main__":
    assert subsets([]) == [[]]
    assert subsets([9, 9]) == [[], [9], [9], [9, 9]]
    assert subsets([5, 7]) == [[], [7], [5], [5, 7]]
    assert len(subsets([9, 12, 15])) == 8
