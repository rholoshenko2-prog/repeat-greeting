name=(input('Как тебя зовут? ').strip())
print('Привет, ' + name + ' ! ')

povtor_str=input('Сколько раз повторить твое имя? ')
povtor=int(povtor_str)

privet=name + ' привет! '

print(privet * povtor)
print('Я повторил твое имя ' + str(povtor) + ' раз!')
