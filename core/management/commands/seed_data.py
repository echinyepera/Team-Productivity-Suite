import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from core.models import User, Project, Task, ProjectMember, Comment

class Command(BaseCommand):
    help = 'Seed the database with sample data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # Create Users
        admin, _ = User.objects.get_or_create(
            username='admin',
            defaults={'email': 'admin@example.com', 'role': 'ADMIN'}
        )
        admin.set_password('admin123')
        admin.save()

        pm, _ = User.objects.get_or_create(
            username='manager',
            defaults={'email': 'pm@example.com', 'role': 'PM'}
        )
        pm.set_password('pm123')
        pm.save()

        member, _ = User.objects.get_or_create(
            username='member',
            defaults={'email': 'member@example.com', 'role': 'TM'}
        )
        member.set_password('member123')
        member.save()

        # Create Projects
        project_names = ['Website Redesign', 'Mobile App Development', 'Marketing Campaign']
        for name in project_names:
            p, created = Project.objects.get_or_create(
                name=name,
                defaults={
                    'description': f'This is a sample description for {name}.',
                    'start_date': date.today(),
                    'end_date': date.today() + timedelta(days=30),
                    'status': 'IP',
                    'created_by': pm
                }
            )
            if created:
                ProjectMember.objects.create(project=p, user=pm, role_in_project='OWNER')
                ProjectMember.objects.create(project=p, user=member, role_in_project='MEMBER')
                ProjectMember.objects.create(project=p, user=admin, role_in_project='MEMBER')

                # Create Tasks for each project
                task_titles = ['Setup environment', 'Design UI', 'Backend implementation', 'Testing']
                for title in task_titles:
                    Task.objects.create(
                        title=title,
                        description=f'Description for {title}',
                        project=p,
                        assigned_to=random.choice([pm, member]),
                        created_by=pm,
                        priority=random.choice(['LOW', 'MED', 'HIGH', 'URG']),
                        status=random.choice(['TODO', 'IP', 'IR', 'DONE']),
                        due_date=date.today() + timedelta(days=random.randint(1, 20)),
                        estimated_hours=random.randint(5, 20)
                    )

        self.stdout.write(self.style.SUCCESS('Successfully seeded data!'))
        self.stdout.write(self.style.SUCCESS('User: admin / Pass: admin123'))
        self.stdout.write(self.style.SUCCESS('User: manager / Pass: pm123'))
        self.stdout.write(self.style.SUCCESS('User: member / Pass: member123'))
