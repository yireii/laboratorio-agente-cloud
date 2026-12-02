import unittest
from tasks import agregar_tarea, completar_tarea, pendientes


class TestTasks(unittest.TestCase):
    def test_agregar_tarea(self):
        tareas = []
        tarea = agregar_tarea(tareas, "Leer documentación")
        self.assertEqual(tarea["titulo"], "Leer documentación")
        self.assertFalse(tarea["completada"])

    def test_completar_tarea(self):
        tareas = []
        agregar_tarea(tareas, "Practicar")
        completar_tarea(tareas, 1)
        self.assertEqual(pendientes(tareas), [])

    def test_agregar_tarea_con_categoria(self):
        tareas = []
        tarea = agregar_tarea(tareas, "Leer documentación", "Estudio")
        self.assertEqual(tarea["categoria"], "Estudio")

    def test_agregar_tarea_con_categoria_vacia(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar_tarea(tareas, "Leer documentación", "")
        with self.assertRaises(ValueError):
            agregar_tarea(tareas, "Leer documentación", "   ")
        with self.assertRaises(ValueError):
            agregar_tarea(tareas, "Leer documentación", None)
        self.assertEqual(tareas, [])

    def test_filtrar_pendientes_por_categoria(self):
        tareas = []
        agregar_tarea(tareas, "Leer documentación", "Estudio")
        agregar_tarea(tareas, "Preparar laboratorio", "Trabajo")
        agregar_tarea(tareas, "Repasar apuntes", "Estudio")
        completar_tarea(tareas, 3)

        filtradas = pendientes(tareas, "estudio")
        self.assertEqual([t["titulo"] for t in filtradas], ["Leer documentación"])

        self.assertEqual(pendientes(tareas, "TRABAJO")[0]["titulo"], "Preparar laboratorio")
        self.assertEqual(len(pendientes(tareas)), 2)
        self.assertEqual(pendientes(tareas, "Inexistente"), [])

    def test_filtrar_categoria_con_espacios_alrededor(self):
        tareas = []
        agregar_tarea(tareas, "Leer documentación", "Estudio")
        agregar_tarea(tareas, "Preparar laboratorio", "Trabajo")

        self.assertEqual(
            pendientes(tareas, " estudio "),
            pendientes(tareas, "estudio"),
        )

    def test_filtrar_categoria_vacia_o_solo_espacios(self):
        tareas = []
        agregar_tarea(tareas, "Leer documentación", "Estudio")
        agregar_tarea(tareas, "Preparar laboratorio", "Trabajo")

        self.assertEqual(pendientes(tareas, ""), [])
        self.assertEqual(pendientes(tareas, "   "), [])


if __name__ == "__main__":
    unittest.main()
