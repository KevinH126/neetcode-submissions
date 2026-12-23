func twoSum(nums []int, target int) []int {
    seen := make(map[int]int)

	for i, num := range nums {
		t := target - num
		if _, exists := seen[t]; exists {
			return []int{seen[t],i}
		}
		seen[num] = i
	}
	return nil
}
