from django.test import TestCase
from django.urls import reverse
from catalogos.models import carrera
from usuarios.models import Usuario


class UsuarioCrudTests(TestCase):
    def setUp(self):
        self.carrera = carrera.objects.create(
            clave='ISC01',
            nombre='Ingeniería en Sistemas',
            duracion=9,
        )

    def test_crear_usuario_encripta_password_y_permite_matricula_vacia(self):
        response = self.client.post(reverse('crearUsuarios'), {
            'nombre': 'Juan',
            'apellidos': 'Pérez',
            'email': 'jdoe@example.com',
            'password': 'MiPassword123!',
            'rol': Usuario.RolChoices.ADMINISTRATIVO,
            'matricula': '',
            'telefono': '5512345678',
            'carrera': '',
            'activo': True,
        })
        self.assertRedirects(response, reverse('listarUsuarios'))

        user = Usuario.objects.get(email='jdoe@example.com')
        self.assertIsNone(user.matricula)
        self.assertNotEqual(user.password, 'MiPassword123!')
        self.assertTrue(user.verify_password('MiPassword123!'))

        # Segundo usuario sin matrícula no debe chocar con unique=True
        response2 = self.client.post(reverse('crearUsuarios'), {
            'nombre': 'María',
            'apellidos': 'García',
            'email': 'mgarcia@example.com',
            'password': 'OtraPassword123!',
            'rol': Usuario.RolChoices.DOCENTE,
            'matricula': '',
            'telefono': '',
            'carrera': self.carrera.pk,
            'activo': True,
        })
        self.assertRedirects(response2, reverse('listarUsuarios'))
        self.assertEqual(Usuario.objects.count(), 2)

    def test_editar_usuario_conserva_password_si_se_deja_vacio(self):
        user = Usuario(
            nombre='Ana',
            apellidos='López',
            email='alopez@example.com',
            rol=Usuario.RolChoices.ALUMNO,
            matricula='20260001',
            carrera=self.carrera,
            activo=True,
        )
        user.set_password('ClaveInicial123')
        user.save()
        original_hash = user.password

        response = self.client.post(reverse('editarUsuarios', args=[user.pk]), {
            'nombre': 'Ana Sofía',
            'apellidos': 'López',
            'email': 'alopez@example.com',
            'password': '',
            'rol': Usuario.RolChoices.ALUMNO,
            'matricula': '20260001',
            'telefono': '5599887766',
            'carrera': self.carrera.pk,
            'activo': True,
        })
        self.assertRedirects(response, reverse('listarUsuarios'))
        user.refresh_from_db()
        self.assertEqual(user.nombre, 'Ana Sofía')
        self.assertEqual(user.password, original_hash)
        self.assertTrue(user.verify_password('ClaveInicial123'))

    def test_listar_y_eliminar_usuario(self):
        user = Usuario(
            nombre='Carlos',
            apellidos='Ruiz',
            email='cruiz@example.com',
            rol=Usuario.RolChoices.COORDINADOR,
        )
        user.set_password('Secreta123')
        user.save()

        list_response = self.client.get(reverse('listarUsuarios'))
        self.assertEqual(list_response.status_code, 200)
        self.assertContains(list_response, 'Carlos Ruiz')
        self.assertContains(list_response, '#7E7B76')
        self.assertContains(list_response, 'fa-pen-to-square')
        self.assertContains(list_response, 'fa-trash')

        del_response = self.client.post(reverse('eliminarUsuarios', args=[user.pk]))
        self.assertRedirects(del_response, reverse('listarUsuarios'))
        self.assertFalse(Usuario.objects.filter(pk=user.pk).exists())
