# Global variables
atm_vault_balance = 50000000
user_account_balance = 10000000


def display_balances():
    """
    Hiển thị số dư tài khoản và tiền mặt trong ATM.

    Returns:
        None
    """
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")


def deposit_money(amount):
    """
    Nạp tiền vào tài khoản.

    Parameters:
        amount: Số tiền muốn nạp.

    Returns:
        True nếu giao dịch thành công.
    """
    global user_account_balance
    global atm_vault_balance

    user_account_balance += amount
    atm_vault_balance += amount

    return True


def check_withdrawal_rules(amount):
    """
    Kiểm tra điều kiện rút tiền.

    Parameters:
        amount: Số tiền muốn rút.

    Returns:
        INVALID_AMOUNT
        INVALID_MULTIPLE
        INSUFFICIENT_FUNDS
        ATM_OUT_OF_CASH
        OK
    """
    fee = 1100
    total_deduction = amount + fee

    if amount <= 0:
        return "INVALID_AMOUNT"

    if amount % 50000 != 0:
        return "INVALID_MULTIPLE"

    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"

    return "OK"


def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Thực hiện giao dịch rút tiền.

    Parameters:
        total_deduction: Tổng tiền bị trừ khỏi tài khoản.
        amount_to_dispense: Số tiền ATM trả cho khách.

    Returns:
        None
    """
    global user_account_balance
    global atm_vault_balance

    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense

    print("Giao dịch đang xử lý...")
    print("Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(
        f"Số dư tài khoản còn lại: "
        f"{user_account_balance:,} VND."
    )


def deposit_menu():
    """
    Menu nạp tiền.

    Returns:
        None
    """
    print("\n--- NẠP TIỀN ---")

    amount = input("Nhập số tiền muốn nạp: ")

    if not amount.isdigit():
        print("Số tiền không hợp lệ")
        return

    amount = int(amount)

    if amount <= 0:
        print("Số tiền không hợp lệ")
        return

    result = deposit_money(amount)

    if result:
        print(
            f"Giao dịch thành công! "
            f"Số dư tài khoản hiện tại: "
            f"{user_account_balance:,} VND."
        )


def withdraw_menu():
    """
    Menu rút tiền.

    Returns:
        None
    """
    print("\n--- RÚT TIỀN ---")

    amount = input("Nhập số tiền cần rút: ")

    if not amount.isdigit():
        print("Số tiền không hợp lệ")
        return

    amount = int(amount)

    status = check_withdrawal_rules(amount)

    match status:
        case "INVALID_AMOUNT":
            print("Số tiền không hợp lệ")

        case "INVALID_MULTIPLE":
            print("Số tiền rút phải là bội số của 50,000")

        case "INSUFFICIENT_FUNDS":
            print(
                "Giao dịch thất bại: "
                "Số dư tài khoản không đủ."
            )

        case "ATM_OUT_OF_CASH":
            print(
                "Giao dịch thất bại: "
                "Máy ATM không đủ tiền mặt để phục vụ."
            )

        case "OK":
            fee = 1100
            total_deduction = amount + fee

            execute_withdrawal(
                total_deduction,
                amount
            )


def main():
    """
    Hàm điều khiển chương trình ATM.

    Returns:
        None
    """
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")

        choice = input("Vui lòng chọn giao dịch (1-4): ")

        match choice:
            case "1":
                display_balances()

            case "2":
                deposit_menu()

            case "3":
                withdraw_menu()

            case "4":
                print(
                    "Cảm ơn quý khách đã sử dụng dịch vụ!"
                )
                break

            case _:
                print("Lựa chọn không hợp lệ.")


main()