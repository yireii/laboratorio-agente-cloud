import unittest
from tasks import agregar_tarea, completar_tarea, eliminar_tarea, pendientes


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

    def test_eliminar_tarea_existente(self):
        tareas = []
        agregar_tarea(tareas, "Leer documentación", "Estudio")
        agregar_tarea(tareas, "Preparar laboratorio", "Trabajo")

        eliminada = eliminar_tarea(tareas, 1)

        self.assertEqual(eliminada["id"], 1)
        self.assertEqual(eliminada["titulo"], "Leer documentación")
        self.assertEqual(len(tareas), 1)

    def test_eliminar_tarea_inexistente(self):
        tareas = []
        agregar_tarea(tareas, "Leer documentación", "Estudio")

        with self.assertRaises(ValueError) as contexto:
            eliminar_tarea(tareas, 99)
        self.assertEqual(str(contexto.exception), "Tarea no encontrada")
        self.assertEqual(len(tareas), 1)

    def test_eliminar_tarea_mantiene_ids_y_orden(self):
        tareas = []
        agregar_tarea(tareas, "Leer documentación", "Estudio")
        agregar_tarea(tareas, "Preparar laboratorio", "Trabajo")
        agregar_tarea(tareas, "Repasar apuntes", "Estudio")

        eliminar_tarea(tareas, 2)

        self.assertEqual([t["id"] for t in tareas], [1, 3])
        self.assertEqual(
            [t["titulo"] for t in tareas],
            ["Leer documentación", "Repasar apuntes"],
        )

    def test_agregar_tarea_no_repite_ids_tras_eliminar(self):
        tareas = []
        agregar_tarea(tareas, "Leer documentación", "Estudio")
        agregar_tarea(tareas, "Preparar laboratorio", "Trabajo")

        eliminar_tarea(tareas, 1)
        nueva = agregar_tarea(tareas, "Repasar apuntes", "Estudio")

        self.assertEqual(nueva["id"], 3)
        self.assertEqual([t["id"] for t in tareas], [2, 3])

        eliminar_tarea(tareas, 3)
        otra = agregar_tarea(tareas, "Ordenar apuntes", "Estudio")
        self.assertEqual(otra["id"], 3)
        self.assertEqual(len({t["id"] for t in tareas}), len(tareas))

    def test_agregar_tarea_en_lista_vacia_usa_id_uno(self):
        tareas = []
        self.assertEqual(agregar_tarea(tareas, "Leer documentación")["id"], 1)

        tareas_vacias_tras_eliminar = []
        agregar_tarea(tareas_vacias_tras_eliminar, "Leer documentación")
        eliminar_tarea(tareas_vacias_tras_eliminar, 1)
        self.assertEqual(
            agregar_tarea(tareas_vacias_tras_eliminar, "Repasar apuntes")["id"], 1
        )


if __name__ == "__main__":
    unittest.main()
