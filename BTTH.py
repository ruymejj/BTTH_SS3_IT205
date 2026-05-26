while True:
    employees_n = int(input('Nhập số lượng nhân viên: '))

    for n in range(employees_n):
        print(f'Nhân viên: {n+ 1}')
        full_name = input('Nhập tên nhân viên: ')
        number_work = int(input('Số ngày đi làm: '))
        print()
        print('THÔNG TIN NHÂN VÊN')
        print(f'Tên: {full_name}')
        print(f'Số ngày đi làm: {number_work}')
        if number_work >= 20:
            print(f'Nhân viên chuyên cần tốt')
        else:
            print('Cần cải thiện điểm chuyên cần!')
        print()

    choose = input('Tiếp tục chương trình? (y/n): ')
    if choose == 'n':
        print('Kết thúc chương trình')
        break