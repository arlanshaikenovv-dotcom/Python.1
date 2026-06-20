# task 1
class spaceShip:
    def __init__(self, name: str = '', health=10, position=0):
        self.name = name
        self.health = health
        self.position = position

    def moveLeft(self):
        self.position -= 1

    def moveRight(self):
        self.position += 1

    def wasHit(self):
        self.health -= 5

        if self.health <= 0:
            print('Извините, ваш корабль был сбит слишком много раз. Хотите сыграть еще?')


falcon = spaceShip(name='Falcon')
falcon.moveLeft()
falcon.moveLeft()
falcon.moveRight()
print(falcon.position)


# task 2
class figther(spaceShip):
    def __init__(self, weapon = '', remainingPower=5, name: str = '', health=10, position=0):
        self.weapon = weapon
        self.remainingPower = remainingPower
        super().__init__(name, health, position)

    def fire(self):
        if self.remainingPower > 0:
            self.remainingPower -= 1
        else:
            print('У тебя не осталось оружейной мощности')


destroyer = figther(name='destoyer', weapon='Лазер', remainingPower=10)
destroyer.moveRight()
print(destroyer.position)


# falcon другой класс
# task 3
class shieldShip(figther):
    def __init__(self, shieldStrength = 25,  weapon = '', remainingPower=5, name: str = '', health=10, position=0):
        self.shieldStrength = shieldStrength
        super().__init__(weapon, remainingPower, name, health, position )

    def wasHit(self):
        if self.shieldStrength > 0:
            self.shieldStrength -= 5
        else:
            super().wasHit(figther)


defender = shieldShip( name  = 'defender', weapon = 'cannon', remainingPower = 10 )
defender.moveRight()
defender.fire()
defender.wasHit()
print(defender.shieldStrength, defender.health)
defender.wasHit()
print(defender.shieldStrength, defender.health)
# он все равно говорит о большом количество неточностей но работает