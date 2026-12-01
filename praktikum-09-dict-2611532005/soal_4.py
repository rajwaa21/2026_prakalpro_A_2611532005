list_absen = input().split()
list_kumpul = input().split()

list_kumpul_set = set(list_kumpul)
tidak_kumpul = set(list_absen) - (list_kumpul_set)

print("Submitted: ", len(list_kumpul_set), "students")
print("Not submitted: ", len(tidak_kumpul), "students")

for number in list_absen:
    if number not in list_kumpul_set:
        print(number)