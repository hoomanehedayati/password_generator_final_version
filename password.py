import passlibrary
def main():
    password = passlibrary.insert_pass()
    strength = passlibrary.password_strenght(password)
    while not passlibrary.check_password(strength):
        password = passlibrary.password_generator()
        strength = passlibrary.password_strenght(password)
    cesar = passlibrary.caeser_sipher(password)
    print("Your final password is:", cesar)
main()
