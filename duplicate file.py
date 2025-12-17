output_file =open('dupli1.txt',"w")

input_file = open('dupli2.txt',"r")

lines_seen_so_far= set()
print("eliminating duplicating file....")

for line in input_file:
        if line not in lines_seen_so_far:
                output_file.write(line)
                lines_seen_so_far.add(line)


input_file.close()
output_file.close()
