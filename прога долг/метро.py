class Vertex:
    # вершины
    def __init__(self):
        self.links = []

    def add_link(self, link):
        if link not in self.links:
            self.links.append(link)


class Link:
    # связи
    def __init__(self, v1, v2, dist=1.0):
        self.v1 = v1
        self.v2 = v2
        self.dist = dist
        v1.add_link(self)
        v2.add_link(self)

    def get_other_vertex(self, vertex):
        if vertex == self.v1:
            return self.v2
        return self.v1

    def contains_vertices(self, v1, v2):
        return (self.v1 == v1 and self.v2 == v2) or (self.v1 == v2 and self.v2 == v1)

    def __eq__(self, other):
        return isinstance(other, Link) and self.contains_vertices(other.v1, other.v2)


class LinkedGraph:
    # граф для поиска пути
    def __init__(self):
        self._links = []
        self._vertex = []

    def add_vertex(self, v):
        if v not in self._vertex:
            self._vertex.append(v)

    def add_link(self, link):
        for existing_link in self._links:
            if existing_link.contains_vertices(link.v1, link.v2):
                return
        self._links.append(link)
        self.add_vertex(link.v1)
        self.add_vertex(link.v2)

    def _find_link(self, v1, v2):
        for link in self._links:
            if link.contains_vertices(v1, v2):
                return link
        return None

    def find_path(self, start_v, stop_v):
        # алг Дейкстры
        distances = {x: float('inf') for x in self._vertex}
        old_vertex = {x: None for x in self._vertex}
        old_vertex_link = {x: None for x in self._vertex}

        distances[start_v] = 0
        unvisited = set(self._vertex)

        while unvisited:
            current_vertex = None
            min_distance = float('inf')
            for vertex in unvisited:
                if distances[vertex] < min_distance:
                    min_distance = distances[vertex]
                    current_vertex = vertex

            if current_vertex is None or current_vertex == stop_v:
                break

            unvisited.remove(current_vertex)

            for link in current_vertex.links:
                if link not in self._links:
                    continue
                neighbor = link.get_other_vertex(current_vertex)
                if neighbor not in unvisited:
                    continue

                new_distance = distances[current_vertex] + link.dist
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    old_vertex[neighbor] = current_vertex
                    old_vertex_link[neighbor] = link

        vertex_path = []
        current = stop_v
        while current is not None:
            vertex_path.append(current)
            current = old_vertex[current]
        vertex_path.reverse()

        link_path = []
        for i in range(len(vertex_path) - 1):
            link = self._find_link(vertex_path[i], vertex_path[i + 1])
            if link:
                link_path.append(link)

        return vertex_path, link_path


class Station(Vertex):
    def __init__(self, name):
        super().__init__()
        self.name = name

    def __repr__(self):
        return self.name


class LinkMetro(Link):
    def __init__(self, v1, v2, dist):
        super().__init__(v1, v2, dist)

map2 = LinkedGraph()
v1 = Vertex()
v2 = Vertex()
v3 = Vertex()
v4 = Vertex()
v5 = Vertex()
map2.add_link(Link(v1, v2))
map2.add_link(Link(v2, v3))
map2.add_link(Link(v2, v4))
map2.add_link(Link(v3, v4))
map2.add_link(Link(v4, v5))
assert len(map2._links) == 5, "неверное число связей в списке _links класса LinkedGraph"
assert len(map2._vertex) == 5, "неверное число вершин в списке _vertex класса LinkedGraph"
map2.add_link(Link(v2, v1))
assert len(map2._links) == 5, "метод add_link() добавил связь Link(v2, v1), хотя уже имеется связь Link(v1, v2)"
path = map2.find_path(v1, v5)
s = sum([x.dist for x in path[1]])
assert s == 3, "неверная суммарная длина маршрута, возможно, некорректно работает объект-свойство dist"
assert issubclass(Station, Vertex) and issubclass(LinkMetro, Link), "класс Station должен наследоваться от класса Vertex, а класс LinkMetro от класса Link"
map2 = LinkedGraph()
v1 = Station("1")
v2 = Station("2")
v3 = Station("3")
v4 = Station("4")
v5 = Station("5")
map2.add_link(LinkMetro(v1, v2, 1))
map2.add_link(LinkMetro(v2, v3, 2))
map2.add_link(LinkMetro(v2, v4, 7))
map2.add_link(LinkMetro(v3, v4, 3))
map2.add_link(LinkMetro(v4, v5, 1))
assert len(map2._links) == 5, "неверное число связей в списке _links класса LinkedGraph"
assert len(map2._vertex) == 5, "неверное число вершин в списке _vertex класса LinkedGraph"
path = map2.find_path(v1, v5)
assert str(path[0]) == '[1, 2, 3, 4, 5]', path[0]
s = sum([x.dist for x in path[1]])
assert s == 7, "неверная суммарная длина маршрута для карты метро"