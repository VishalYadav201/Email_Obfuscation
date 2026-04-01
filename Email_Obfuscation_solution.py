with open('file_b.txt') as f:
	file_b = f.read().split()

	list_mail = []

	unique_mail = dict()


	for mail in file_b:
		list_mail.append(mail)

	count = 0
	for i in list_mail:
		if i not in unique_mail:
			count += 1
			unique_mail[i] = f'[some code {count}]'		

	# print(unique_mail)


#code for mail

with open('file_a.txt') as f:
	file_a = f.readlines()

	for line in file_a:
		for i in unique_mail.keys():
			if i in line:
				line = line.replace(i, unique_mail[i])
		with open('file_c.txt', 'a') as file:
			file.write(line)


#reverse

with open('file_a.txt') as f:
	file_a = f.readlines()

	for line in file_a:
		for i in unique_mail.values():
			if i in line:
				line = line.replace(unique_mail.keys() , i)
		with open('file_d.txt', 'a') as file:
			file.write(line)

