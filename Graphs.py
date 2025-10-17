import matplotlib.pyplot as plt
import networkx as nx

class MathGraph:
    def init(self):
        self.adjacency_matrix = []  # Изначально граф не содержит вершин и смежных графов
        self.vertices_number = 0    

    def load_from_edge_list(self, file_path):
        # Загрузка данных о графе из файла, представляющего список ребер
        with open(file_path, 'r') as file:
            self.vertices_number = int(file.readline().strip())
            # Инициализируем матрицу смежности нулями
            self.adjacency_matrix = [[0] * self.vertices_number for _ in range(self.vertices_number)]
            for line in file:
                parts = line.split()
                if len(parts) == 3:
                    # Преобразуем результат функции map в список, затем распаковываем значения
                    vertex1, vertex2 = map(int, parts[:2])  # Преобразование в целочисленные значения
                    weight = float(parts[2])  # Преобразование в вещественное число
                    self.add_edge(vertex1, vertex2, weight)

    def load_from_adjacency_matrix(self, file_path):
        # Загрузка данных о графе из файла, представляющего матрицу смежности
        with open(file_path, 'r') as file:
            self.vertices_number = int(file.readline().strip())
            self.adjacency_matrix = []
            for _ in range(self.vertices_number):
                line = file.readline().strip()
                self.adjacency_matrix.append([float(num) for num in line.split()])
            

    def save_to_file(self, file_path, format_type='matrix'):
        # Сохранение графа в файл формата списка ребер или матрицы смежности
        with open(file_path, 'w') as file:
            if format_type == 'matrix':
                file.write(str(self.vertices_number) + '\n')
                for row in self.adjacency_matrix:
                    file.write(' '.join(map(str, row)) + '\n')

    def save_to_file2(self, filename):
        with open(filename, 'w') as file:
            # Записываем количество вершин
            file.write(str(self.vertices_number) + '\n')
            
            # Записываем каждое ребро в виде “vertex1 vertex2 weight”
            for i in range(self.vertices_number):
                for j in range(i + 1, self.vertices_number):  # Используем j = i + 1 чтобы не повторять рёбра
                    weight = self.adjacency_matrix[i][j]
                    if weight != 0:  # Игнорируем рёбра с весом 0
                        # Пишем ребро в файл, увеличивая индексы на 1 для соответствия условию задачи
                        file.write(f"{i + 1} {j + 1} {weight}\n")

    def add_vertex(self):
        # Добавление вершины
        self.vertices_number += 1
        for row in self.adjacency_matrix:
            row.append(0.0)  # Добавляем нулевой вес для новой вершины
        # Добавляем новую строку для новой вершины с нулевыми весами
        self.adjacency_matrix.append([0.0] * self.vertices_number)

    def remove_vertex(self, vertex):
        # Удаление вершины
        if 0 < vertex <= self.vertices_number:
            # Удаление столбца
            for row in self.adjacency_matrix:
                del row[vertex - 1]
            # Удаление строки
            del self.adjacency_matrix[vertex - 1]
            self.vertices_number -= 1

    def add_edge(self, vertex1, vertex2, weight):
        # Добавление ребра с весом
        if 0 < vertex1 <= self.vertices_number and 0 < vertex2 <= self.vertices_number:
            self.adjacency_matrix[vertex1 - 1][vertex2 - 1] = weight
            self.adjacency_matrix[vertex2 - 1][vertex1 - 1] = weight

    def remove_edge(self, vertex1, vertex2):
        # Удаление ребра
        if 0 < vertex1 <= self.vertices_number and 0 < vertex2 <= self.vertices_number:
            self.adjacency_matrix[vertex1 - 1][vertex2 - 1] = 0
            self.adjacency_matrix[vertex2 - 1][vertex1 - 1] = 0

    def vertices_count(self):
        # Количество вершин
        return self.vertices_number

    def edges_count(self):
        # Количество ребер
        return sum(1 for row in self.adjacency_matrix for v in row if v != 0) // 2

    def are_adjacent(self, vertex1, vertex2):
        # Проверка смежности вершин
        if self.adjacency_matrix[vertex1 - 1][vertex2 - 1] != 0:
            return True
        else:
            return False
    def get_edge_weight(self, vertex1, vertex2):
        # Вес ребра
        return self.adjacency_matrix[vertex1 - 1][vertex2 - 1]

    def visualize_graph(self):
        G = nx.Graph()  # Создаем пустой неориентированный граф
        # Добавляем вершины
        G.add_nodes_from(range(1, self.vertices_number + 1))

        # Добавляем ребра
        for i in range(self.vertices_number):
            for j in range(i + 1, self.vertices_number):
                if self.adjacency_matrix[i][j] != 0:
                    G.add_edge(i + 1, j + 1, weight=self.adjacency_matrix[i][j])

        # Рисуем граф
        pos = nx.circular_layout(G)  # Располагаем вершины на окружности
        nx.draw(G, pos, with_labels=True)  # Рисуем вершины и ребра
        edge_labels = nx.get_edge_attributes(G, 'weight')  # Подписи весов ребер
        nx.draw_networkx_edge_labels(G, pos=pos, edge_labels=edge_labels)  # Рисуем веса ребер

        plt.show()  # Отображаем график
        
    def minimum_degree(self):
        # Минимальная степень графа
        degrees = [
            sum(1 for v in row if v != 0)
            for row in self.adjacency_matrix
        ]
        return min(degrees) if degrees else 0

def print_menu():
    print("\nМеню:")
    print("1. Загрузить граф из файла матрицы смежности")
    print("2. Загрузить граф из файла списка ребер")
    print("3. Добавить вершину")
    print("4. Удалить вершину")
    print("5. Добавить ребро")
    print("6. Удалить ребро")
    print("7. Вывести количество вершин")
    print("8. Вывести количество ребер")
    print("9. Проверить смежность вершин")
    print("10. Получить вес ребра")
    print("11. Вывести минимальную степень графа")
    print("12. Визуализировать граф")
    print("13. Сохранить граф в файл (матрица смежности)")
    print("14. Сохранить граф в файл (список ребер)")
    print("0. Выход")


def main():
    graph = MathGraph()
    graph.adjacency_matrix = []
    graph.vertices_number = 0
    while True:
        print_menu()
        choice = input("Выберите действие: ")

        if choice == "1":
            filename = input("Введите имя файла: ")
            graph.load_from_adjacency_matrix(filename)
            print("Граф загружен из файла матрицы смежности.")

        elif choice == "2":
            filename = input("Введите имя файла: ")
            graph.load_from_edge_list(filename)
            print("Граф загружен из файла списка ребер.")

        elif choice == "3":
            graph.add_vertex()
            print("Вершина добавлена.")

        elif choice == "4":
            vertex = int(input("Введите номер вершины для удаления: "))
            graph.remove_vertex(vertex)
            print(f"Вершина {vertex} удалена.")

        elif choice == "5":
            vertex1 = int(input("Введите номер первой вершины: "))
            vertex2 = int(input("Введите номер второй вершины: "))
            weight = float(input("Введите вес ребра: "))
            graph.add_edge(vertex1, vertex2, weight)
            print(f"Ребро между вершинами {vertex1} и {vertex2} добавлено.")

        elif choice == "6":
            vertex1 = int(input("Введите номер первой вершины: "))
            vertex2 = int(input("Введите номер второй вершины: "))
            graph.remove_edge(vertex1, vertex2)
            print(f"Ребро между вершинами {vertex1} и {vertex2} удалено.")

        elif choice == "7":
            print(f"Количество вершин: {graph.vertices_count()}")

        elif choice == "8":
            print(f"Количество ребер: {graph.edges_count()}")

        elif choice == "9":
            vertex1 = int(input("Введите номер первой вершины: "))
            vertex2 = int(input("Введите номер второй вершины: "))
            if graph.are_adjacent(vertex1, vertex2):
                print("Вершины смежные.")
            else:
                print("Вершины не смежные.")

        elif choice == "10":
            vertex1 = int(input("Введите номер первой вершины: "))
            vertex2 = int(input("Введите номер второй вершины: "))
            weight = graph.get_edge_weight(vertex1, vertex2)
            print(f"Вес ребра между вершинами {vertex1} и {vertex2}: {weight}")

        elif choice == "11":
            min_degree = graph.minimum_degree()
            print(f"Минимальная степень графа: {min_degree}")

        elif choice == "13":
            filename = input("Введите имя файла для сохранения: ")
            graph.save_to_file(filename)
            print(f"Граф сохранен в файл {filename}.")

        elif choice == "14":
            filename = input("Введите имя файла для сохранения: ")
            graph.save_to_file2(filename)
            print(f"Граф сохранен в файл {filename}.")

        elif choice == "12":
             graph.visualize_graph()

            

        elif choice == "0":
            print("Выход из программы.")
            break

        else:
            print("Неверный ввод. Пожалуйста, попробуйте снова.")

if __name__ == "__main__":
    main()
