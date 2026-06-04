parking_detail = [{'id': 'P001', 'type': 'Xe may', 'owner': 'Nguyen Van A'}]


while True: 
    user_choice = input ("""                                 
====================================================
        Quan ly bai xe - Smart parking
====================================================
1.Them xe moi vao bai
2.Hien thi danh sach xe trong bai
3.Xoa xe khoi bai (khi xe ra)
4.Thoat chuong trinh
====================================================
Hay nhap lua chon:
""")
    
    if user_choice == '4':
        print("Da Thoat!")
        break

    if user_choice == '1':
        break

    elif user_choice == '2':
        header = print(f"id   | type   | owner")
        for index, parking in enumerate (parking_detail, start='1'):
            parking_id = parking("id")
            parking_type = parking("type")
            parking_owner = parking("owner")
        print({f""})


    elif user_choice == '3':
        break

