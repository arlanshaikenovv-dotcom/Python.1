def enterYourPassword():
    correctPassword = 'Verstappen33'
    userPassword = input('Твой пароль:')
    while userPassword != correctPassword:
        correctPassword = 'Verstappen33'
        userPassword = (input('Попробуйте еще раз:'))



    print('Вы успешно авторизовались!')