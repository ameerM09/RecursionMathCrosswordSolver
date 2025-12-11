from typing import  Dict, List, Set

# get_subset_sums function (stays here, outside the class)
def get_subset_sums(numbers: Set[int], target: int, len_required: int) -> List[Set[int]]:
    if len_required < 0:
        return []
    elif len(numbers) == 0 and target == 0 and len_required == 0:
        smallest_list = [set()]
        return smallest_list
    elif len(numbers) == 0 and target != 0:
        return []
    elif len(numbers) == 0 and len_required != 0:
        return []
    else:
        removed_num = numbers.pop()
        result_list = get_subset_sums(numbers, target - removed_num, len_required - 1)
        for s in result_list:
            s.add(removed_num)

        other_list = get_subset_sums(numbers, target, len_required)
        numbers.add(removed_num)

        return other_list + result_list