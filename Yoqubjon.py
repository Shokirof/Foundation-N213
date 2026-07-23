def majoriy_element(ls):
	if len(ls) == 0:
		return -1
	for x in range(len(ls)):
		if ls.count(x) > ls.count(x+1):
			return ls[x]
		else:
			return ls[x]
if __name__ == "__main__":
	print(majoriy_element([1,1,1,2,23,2,3,]))
