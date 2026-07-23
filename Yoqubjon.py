def majoriy_element(ls):
	if len(ls) == 0:
		return -1
	for x in ls:
		if ls.count(x) > ls.count(x+1):
			return x
if __name__ == "__main__":
	print(majoriy_element([7]))
