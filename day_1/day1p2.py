with open("input_day_1.txt","r") as f:
	from collections import Counter
	l =[]
	for i in f:
		l.append(int(i))
	s = Counter(l)
	s =s.most_common()[-3:]
	print(s)
	a = 1
	for i in s:
		a*= i[0]
	print(a)
	


