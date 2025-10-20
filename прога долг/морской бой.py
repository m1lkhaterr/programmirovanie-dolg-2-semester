import random
from pprint import pprint


class Ship:
    def __init__(self, length, tp=1, x=None, y=None):
        self._length = length
        self._tp = tp
        self._x = x
        self._y = y
        self._is_move = True
        self._cells = [1] * length

    def set_start_coords(self, x, y):
        self._x = x
        self._y = y

    def get_start_coords(self):
        return self._x, self._y

    def get_tp(self):
        return self._tp

    def get_is_move(self):
        return self._is_move

    def get_length(self):
        return self._length

    def move(self, go):
        if self._is_move:
            if self._tp == 1:
                self._x += go
            else:
                self._y += go
            return True
        return False

    #проверка на столкновение с другим кораблем ship
    def is_collide(self, ship):
        if self._x is None or ship.get_start_coords()[0] is None:
            return False

        #координаты корабля
        x0, y0 = self._x, self._y
        x1, y1 = x0, y0
        if self._tp == 1:
            x1 += self._length - 1
        else:
            y1 += self._length - 1

        #координаты другого корабля
        dx0, dy0 = ship.get_start_coords()
        dx1, dy1 = dx0, dy0
        if ship.get_tp() == 1:
            dx1 += ship.get_length() - 1
        else:
            dy1 += ship.get_length() - 1

        #проверка на столкновение
        if x1 < dx0 - 1 or x0 > dx1 + 1:
            return False
        if y1 < dy0 - 1 or y0 > dy1 + 1:
            return False
        return True

    def is_out_pole(self, size=10):
        if self._x is None or self._y is None:
            return True
        if self._tp == 1:
            return self._x < 0 or self._x + self._length > size or self._y < 0 or self._y >= size
        else:
            return self._x < 0 or self._x >= size or self._y < 0 or self._y + self._length > size

    def __getitem__(self, idx):
        return self._cells[idx]

    def __setitem__(self, idx, value):
        self._cells[idx] = value
        # попадание
        if value == 2:
            self._is_move = False


class GamePole:
    def __init__(self, size):
        self._size = size
        self._ships = []

    def init(self):
        self._ships = [
            Ship(4, tp=random.randint(1, 2)),
            Ship(3, tp=random.randint(1, 2)),
            Ship(3, tp=random.randint(1, 2)),
            Ship(2, tp=random.randint(1, 2)),
            Ship(2, tp=random.randint(1, 2)),
            Ship(2, tp=random.randint(1, 2)),
            Ship(1, tp=random.randint(1, 2)),
            Ship(1, tp=random.randint(1, 2)),
            Ship(1, tp=random.randint(1, 2)),
            Ship(1, tp=random.randint(1, 2))
        ]


        for ship in self._ships:
            while True:
                x = random.randint(0, self._size - 1)
                y = random.randint(0, self._size - 1)
                ship.set_start_coords(x, y)

                if self.valid_position(ship):
                    break

        return self

    def get_ships(self):
        return self._ships

    def valid_position(self, ship):
        # корабль за пределами поля
        if ship.is_out_pole(self._size):
            return False
        for other_ship in self._ships:
            # корабль не размещен
            if other_ship.get_start_coords() == (None, None):
                continue
            # столкновение
            if other_ship != ship and ship.is_collide(other_ship):
                return False
        return True

    def move_ships(self):
        for ship in self._ships:
            if not ship.get_is_move():
                continue

            start_x, start_y = ship.get_start_coords()

            go = random.choice([-1, 1])
            ship.move(go)

            if not self.valid_position(ship):
                # меняем направление
                ship.set_start_coords(start_x, start_y)
                ship.move(go * -1)
                if not self.valid_position(ship):
                    ship.set_start_coords(start_x, start_y)

    def build_pole(self):
        pole = [[0 for _ in range(self._size)] for _ in range(self._size)]

        for ship in self._ships:
            x, y = ship.get_start_coords()
            if (x, y) == (None, None):
                continue
            # горизонтальный
            if ship.get_tp() == 1:
                for i in range(ship.get_length()):
                    pole[y][x + i] = ship[i]
            # вертикальный
            else:
                for i in range(ship.get_length()):
                    pole[y + i][x] = ship[i]

        return pole

    def show(self):
        pole = self.build_pole()
        pprint(pole)

    def get_pole(self):
        pole = self.build_pole()
        return tuple(tuple(row) for row in pole)

# Tests
ship = Ship(2)
ship = Ship(2, 1)
ship = Ship(3, 2, 0, 0)
assert ship._length == 3 and ship._tp == 2 and ship._x == 0 and ship._y == 0, "неверные значения атрибутов объекта класса Ship"
assert ship._cells == [1, 1, 1], "неверный список _cells"
assert ship._is_move, "неверное значение атрибута _is_move"
ship.set_start_coords(1, 2)
assert ship._x == 1 and ship._y == 2, "неверно отработал метод set_start_coords()"
assert ship.get_start_coords() == (1, 2), "неверно отработал метод get_start_coords()"
ship.move(1)
s1 = Ship(4, 1, 0, 0)
s2 = Ship(3, 2, 0, 0)
s3 = Ship(3, 2, 0, 2)
assert s1.is_collide(s2), "неверно работает метод is_collide() для кораблей Ship(4, 1, 0, 0) и Ship(3, 2, 0, 0)"
assert s1.is_collide(
    s3) == False, "неверно работает метод is_collide() для кораблей Ship(4, 1, 0, 0) и Ship(3, 2, 0, 2)"
s2 = Ship(3, 2, 1, 1)
assert s1.is_collide(s2), "неверно работает метод is_collide() для кораблей Ship(4, 1, 0, 0) и Ship(3, 2, 1, 1)"
s2 = Ship(3, 1, 8, 1)
assert s2.is_out_pole(10), "неверно работает метод is_out_pole() для корабля Ship(3, 1, 8, 1)"
s2 = Ship(3, 2, 1, 5)
assert s2.is_out_pole(10) == False, "неверно работает метод is_out_pole(10) для корабля Ship(3, 2, 1, 5)"
s2[0] = 2
assert s2[0] == 2, "неверно работает обращение ship[indx]"
p = GamePole(10)
p.init()
for nn in range(5):
    for s in p._ships:
        assert s.is_out_pole(10) == False, "корабли выходят за пределы игрового поля"
        for ship in p.get_ships():
            if s != ship:
                assert s.is_collide(ship) == False, "корабли на игровом поле соприкасаются"
    p.move_ships()

gp = p.get_pole()
assert type(gp) == tuple and type(gp[0]) == tuple, "метод get_pole должен возвращать двумерный кортеж"
assert len(gp) == 10 and len(gp[0]) == 10, "неверные размеры игрового поля, которое вернул метод get_pole"
pole_size_8 = GamePole(8)
pole_size_8.init()
print("\n Passed")