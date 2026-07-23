def apply_discount_and_sort(prices):
	res = []
	for x in prices:
		x = x - x * 0.15
		res.append(x)
	return sorted(res,reverse = True)

if __name__ == "__main__":
	ls = [100,250,75,150,300]
	res = apply_discount_and_sort(ls)
	print(res)
