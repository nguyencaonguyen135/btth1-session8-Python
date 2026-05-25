username = ""
video_title = ""
video_description = ""
hashtags = []

while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT VIDEO TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == 1:
        username = input("Nhập tên tài khoản: ").strip()
       
        if username == "":
            print("Tên tài khoản không được rỗng")
            continue

        video_title = input("Nhập tiêu đề video: ").strip()
        video_description = input("Nhập mô tả video: ").strip()

        if video_description == "":
            print("Mô tả video không được rỗng")
            continue

        hashtag_input = input(
            "Nhập danh sách hashtag (cách nhau bởi dấu phẩy): "
        )


        username = username.strip()
        video_title = video_title.title()
        video_description = video_description.strip()
        hashtags = hashtag_input.split(",")
        clean_hashtags = []

        for tag in hashtags:
            clean_hashtags.append(tag.strip())

        hashtags = clean_hashtags

        description_length = len(video_description)
        word_count = len(video_description.split())

   
        print("\n===== BÁO CÁO VIDEO =====")
        print(f"Tài khoản              : {username}")
        print(f"Tiêu đề                : {video_title}")
        print(f"Mô tả                  : {video_description}")
        print(f"Độ dài mô tả           : {description_length}")
        print(f"Số lượng từ            : {word_count}")
        print(f"Danh sách hashtag      : {hashtags}")
        print(f"Số lượng hashtag       : {len(hashtags)}")
        print(f"Mô tả chữ thường       : {video_description.lower()}")
        print(f"Mô tả chữ hoa          : {video_description.upper()}")

 
    elif choice == 2:

        account_name = input(
            "Nhập tên tài khoản TikTok: "
        ).strip()

        if account_name == "":
            print("Tên tài khoản không được rỗng")
            continue

        normalized_account = "@" + account_name.lower()

        print(f"Tài khoản ban đầu      : {account_name}")
        print(f"Tài khoản chuẩn hóa    : {normalized_account}")


    elif choice == 3:

        hashtag = input("Nhập hashtag: ").strip()

        if hashtag == "":
            print("Hashtag không được rỗng")

        elif not hashtag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")

        elif len(hashtag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")

        elif " " in hashtag:
            print("Hashtag không được chứa khoảng trắng")

        else:
            valid = True
            for char in hashtag[1:]:
                if not (char.isalnum() or char == "_"):
                    valid = False
                    break

            if valid:
                print("Hashtag hợp lệ")
                hashtags.append(hashtag)
                print("Đã thêm hashtag vào danh sách")
            else:
                print(
                    "Hashtag chỉ được chứa chữ cái, số hoặc dấu gạch dưới"
                )

    elif choice == 4:

        if video_description == "":
            print("Chưa có mô tả video để tìm kiếm")
            continue

        find_keyword = input("Nhập từ khóa cần tìm: ").strip()

        replace_keyword = input(
            "Nhập từ khóa thay thế: "
        ).strip()

        if find_keyword in video_description:

            count_keyword = video_description.count(find_keyword)

            new_description = video_description.replace(
                find_keyword,
                replace_keyword
            )

            print("\n===== KẾT QUẢ THAY THẾ =====")
            print(f"Mô tả mới: {new_description}")
            print(f"Số lần xuất hiện: {count_keyword}")

        else:
            print("Không tìm thấy từ khóa trong mô tả")

    elif choice == 5:

        print("Thoát chương trình")
        break