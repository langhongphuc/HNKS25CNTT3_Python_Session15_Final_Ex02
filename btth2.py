atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    print('--- SỐ DƯ TÀI KHOẢN ---')
    print(f'Tài khoản của bạn: {user_account_balance:,} VND')
    print(f'(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND')


def deposit_money(amount):
    global atm_vault_balance
    global user_account_balance

    atm_vault_balance += amount
    user_account_balance += amount

    return True

def deposit_menu():
    print('--- NẠP TIỀN ---')
    amount = input('Nhập số tiền muốn nạp: ').strip()

    if amount.isdigit() == False:
        print('Tiền nhập vào phải là số !!!')
        return
    
    amount = int(amount)
    
    if amount <= 0:
        print('Số tiền không hợp lệ')
        return
    
    result = deposit_money(amount)

    if result:
        print(f'Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND')


def check_withdrawal_rules(amount):
    fee = 1100
    actual_amount_deducted = amount + fee

    if amount > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    
    return "OK"

def execute_withdrawal(total_deduction, amount_to_dispense):
    global user_account_balance
    global atm_vault_balance

    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense

    print("Giao dịch đang xử lý...")
    print("Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

def withdraw_menu():
    print("\n--- RÚT TIỀN ---")
    amount = input("Nhập số tiền cần rút: ").strip()

    if amount.isdigit() == False:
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
            print("Giao dịch thất bại: Số dư tài khoản không đủ.")

        case "ATM_OUT_OF_CASH":
            print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")

        case "OK":
            fee = 1100
            total_deduction = amount + fee

            execute_withdrawal(total_deduction, amount)
    
def main():
    while True:
        print('''
============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================
''')
        choice = input('Vui lòng chọn giao dịch (1-4): ').strip()

        match choice:
            case '1':
                display_balances()
            case '2':
                deposit_menu()
            case '3':
                withdraw_menu()
            case '4':
                print('Cảm ơn quý khách đã sử dụng dịch vụ!')
                break
            case _:
                print('Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4')
main()
