def get_social_status(age):
    if not isinstance(age, (float, int)):
        raise ValueError('Введите число!')

    if age < 0:
        raise ValueError('Возраст не может быть меньше 0.')
    elif 0 <= age < 13:
        return 'ребенок'
    elif 13 <= age < 18:
        return 'подросток'
    elif 18 <= age < 50:
        return 'взрослый'
    elif 50 <= age < 65:
        return 'пожилой'
    else:
        return 'пенсионер'
