from django.core.management.base import BaseCommand
from apps.trainings.models import Training, TrainingMaterial, Module, Lesson, UserTraining, LessonProgress
from apps.sessions.models import Professional, SessionBooking
from apps.users.models import CustomUser
from django.utils import timezone
import random

class Command(BaseCommand):
    help = 'Crea datos fake para entrenamientos, profesionales, sesiones y usuarios.'

    def handle(self, *args, **kwargs):
        # Usuarios
        users = []
        for i in range(1, 6):
            user, created = CustomUser.objects.get_or_create(
                username=f'usuario{i}',
                defaults={
                    'email': f'usuario{i}@test.com',
                    'phone': f'+3460000000{i}',
                    'is_premium': bool(i % 2),
                    'consent_privacy': True,
                    'anonymous_display_name': f'Anon{i}',
                }
            )
            if created:
                user.set_password('test1234')
                user.save()
            users.append(user)

        # Profesionales
        profs = []
        for i, spec in enumerate(['Sexólogo', 'Psicólogo', 'Terapeuta de Pareja'], 1):
            prof, _ = Professional.objects.get_or_create(
                name=f'Profesional {i}',
                defaults={
                    'specialization': spec,
                    'accredited': True,
                    'bio': f'{spec} con más de {5+i} años de experiencia en salud sexual y terapia. Ha ayudado a más de {100*i} personas.',
                    'price_individual': 60 + i*10,
                    'price_couple': 90 + i*10,
                }
            )
            profs.append(prof)

        # Entrenamientos
        trainings_data = [
            ('Control de la Erección', 'DE', 'ESSENTIAL', 199.00),
            ('Gestión de la Eyaculación', 'EP', 'PRO', 250.00),
            ('Recupera el Deseo', 'DESEO', 'INDIVIDUAL', 299.00),
            ('Terapia de Pareja', 'PAREJA', 'PAREJA', 350.00),
        ]
        trainings = []
        for title, diff, plan, price in trainings_data:
            training, _ = Training.objects.get_or_create(
                title=title,
                defaults={
                    'description': f'Programa intensivo de {title.lower()} con ejercicios, materiales multimedia y seguimiento profesional. Incluye casos reales y testimonios.',
                    'difficulty_type': diff,
                    'plan_type': plan,
                    'price': price,
                    'includes_email_support': plan != 'ESSENTIAL',
                    'includes_session': plan in ['PRO', 'INDIVIDUAL', 'PAREJA'],
                }
            )
            trainings.append(training)

        # Sesiones
        for i in range(10):
            SessionBooking.objects.get_or_create(
                user=random.choice(users),
                professional=random.choice(profs),
                defaults={
                    'session_type': random.choice(['INDIVIDUAL', 'PAREJA']),
                    'status': random.choices(['PENDING', 'CONFIRMED', 'CANCELLED'], weights=[2, 5, 1])[0],
                    'payment_status': random.choices(['UNPAID', 'PAID'], weights=[1, 4])[0],
                    'scheduled_date': timezone.now() + timezone.timedelta(days=random.randint(1, 30)),
                }
            )

        # Materiales de entrenamiento
        for training in trainings:
            for i in range(2):
                TrainingMaterial.objects.get_or_create(
                    training=training,
                    defaults={
                        'pdf_file': None,
                        'video_url': f'https://www.youtube.com/watch?v=fakevid{training.id}{i}',
                        'audio_file': None,
                    }
                )

        # Módulos y lecciones
        for training in trainings:
            for m in range(1, 4):
                module, _ = Module.objects.get_or_create(
                    training=training,
                    title=f'Módulo {m} de {training.title}',
                    order=m
                )
                for l in range(1, 4):
                    Lesson.objects.get_or_create(
                        module=module,
                        title=f'Lección {l} del módulo {m} ({training.title})',
                        content=f'Contenido realista para la lección {l} del módulo {m} en el entrenamiento {training.title}. Ejercicios prácticos, casos reales y recursos multimedia.',
                        order=l
                    )

        # UserTraining y LessonProgress
        for user in users:
            for training in trainings:
                ut, _ = UserTraining.objects.get_or_create(
                    user=user,
                    training=training
                )
                # Progreso de lecciones
                for module in Module.objects.filter(training=training):
                    for lesson in Lesson.objects.filter(module=module):
                        LessonProgress.objects.get_or_create(
                            user=user,
                            lesson=lesson,
                            defaults={
                                'completed': random.choice([True, False]),
                                'completed_at': timezone.now() if random.choice([True, False]) else None,
                            }
                        )
        self.stdout.write(self.style.SUCCESS('¡Datos fake realistas creados para todos los modelos!'))
