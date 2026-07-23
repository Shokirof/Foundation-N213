def function (nums: list) -> list:
	natija =  []
	for x in nums:
		if x not in natija:
			natija.append(x)

	return natija

if __name__ == "__main__":
	nums = [5,2,2,3,1,4,3,5]
	print(function(nums))
