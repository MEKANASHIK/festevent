"""
Load student data from PromptCraft 2026 dataset into the database.
Usage: python manage.py load_students
"""

from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import datetime
from students.models import Student


class Command(BaseCommand):
    help = 'Load student data from PromptCraft 2026 dataset'

    def handle(self, *args, **options):
        self.stdout.write('🎓 Loading student data for PromptCraft 2026...')
        
        # Dataset from the competition
        STUDENT_DATA = [
            {
                'timestamp': '02-02-2026 22:38',
                'email': 'havyamshp@gmail.com',
                'name': 'Havyamsh Maruthai',
                'roll_no': '24KN5A6107',
                'date_of_joining': '12-06-2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1pBPmNMVrFEVM42xP-vpdfBla16bQtX7S',
                'completion_date': ''
            },
            {
                'timestamp': '02-02-2026 22:55',
                'email': 'amruthaammu0082@gmail.com',
                'name': 'Gandham Amrutha',
                'roll_no': '24KN1A6132',
                'date_of_joining': '01-04-2026',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1GcMGyPVgZun0iNJPNH7FATOz2ZJZf3qh',
                'completion_date': ''
            },
            {
                'timestamp': '02-02-2026 22:55',
                'email': 'ks8897820@gmail.com',
                'name': 'NAGURBEE SHAIK',
                'roll_no': '23KN1A61B4',
                'date_of_joining': '12-08-2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1ejhs5Cw8wlPpuY1ZVhvu-0yto74UzEte',
                'completion_date': ''
            },
            {
                'timestamp': '02-02-2026 23:03',
                'email': 'tadikamallatripura@gmail.com',
                'name': 'Tadikamalla Bala Tripura Sundari',
                'roll_no': '24KN1A61B9',
                'date_of_joining': '12/28/2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=15ByMa0NdmgeE0GlFRlxZB81qm6-RxCMQ',
                'completion_date': '02-02-2026'
            },
            {
                'timestamp': '02-02-2026 23:12',
                'email': 'suhanakausar291@gmail.com',
                'name': 'Mohammad Suhana Kausar',
                'roll_no': '24KN1A6187',
                'date_of_joining': '12/31/2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1vs0iiRFG4NbJbtgm7UQ8ftKptWsBfiHK',
                'completion_date': ''
            },
            {
                'timestamp': '02-03-2026 06:03',
                'email': 'vijayakambhampati89@gmail.com',
                'name': 'Kambhampati Vijaya Sri Vyshnavi Devi',
                'roll_no': '23KN1A6139',
                'date_of_joining': '12-08-2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1s68qMsxS3glh739b59lfcoNpwzFEIqC0',
                'completion_date': ''
            },
            {
                'timestamp': '02-03-2026 10:14',
                'email': 'yarlagaddachaitanya.24@gmail.com',
                'name': 'Yarlagadda Chaitanya',
                'roll_no': '24KN1A61D1',
                'date_of_joining': '12/29/2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1D9X9aI_M_ZAzMzHErTrGEMInskVmy9KU',
                'completion_date': ''
            },
            {
                'timestamp': '02-03-2026 12:27',
                'email': 'gunjaparvathi3@gmail.com',
                'name': 'Gunja parvathi',
                'roll_no': '24KN1A6138',
                'date_of_joining': '12/27/2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1Pxj06K0puuK7xhXgyXiSgSEgZvAQP_vE',
                'completion_date': ''
            },
            {
                'timestamp': '02-03-2026 12:27',
                'email': 'ramyasrigunduboyina@gmail.com',
                'name': 'Gunduboyina Ramyasri',
                'roll_no': '24KN1A6137',
                'date_of_joining': '12/27/2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=13wb9AUsaglpuEtpSanghcU7K_oVsAbuL',
                'completion_date': ''
            },
            {
                'timestamp': '02-03-2026 13:09',
                'email': 'maradanisushma40@gmail.com',
                'name': 'Maradani Sai Madhavi Sushma',
                'roll_no': '24KN1A6183',
                'date_of_joining': '01-02-2026',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=12XkSTjATFz3Sy2Ac1eq7b3Mhbknay7-4',
                'completion_date': ''
            },
            {
                'timestamp': '02-03-2026 13:57',
                'email': 'logisajyoshithsai@gmail.com',
                'name': 'Logisa G L V N Jyoshith Sai',
                'roll_no': '23KN1A6181',
                'date_of_joining': '12-08-2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1Vgd38WaBRqjqHa7-ShntjFf5cTQqmTeA',
                'completion_date': ''
            },
            {
                'timestamp': '02-03-2026 18:12',
                'email': 'satvikayeduresi@gmail.com',
                'name': 'YEDURESI SATVIKA',
                'roll_no': '24KN1A61D2',
                'date_of_joining': '12/29/2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1zfYRvPzprWcdGhEstBVCqA_QZlaKEbVf',
                'completion_date': ''
            },
            {
                'timestamp': '02-05-2026 09:27',
                'email': 'palaganisneha18@gmail.com',
                'name': 'Palagani soma sneha sri',
                'roll_no': '24KN1A6193',
                'date_of_joining': '12/30/2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1et2GZ0YdHJv8k6wOgSyc2rRpCLMs_Z-3',
                'completion_date': ''
            },
            {
                'timestamp': '02-05-2026 10:41',
                'email': 'hemanaidu630@gmail.com',
                'name': 'Kolagani Hema vishnu vardhani',
                'roll_no': '24KN1A6152',
                'date_of_joining': '12/27/2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1tvcOZRCtIAKmZDsJWh7EITbwF57kj6dA',
                'completion_date': ''
            },
            {
                'timestamp': '02-05-2026 21:59',
                'email': 'kotudurgaprasad586@gmail.com',
                'name': 'KOTU DURGAPRASAD',
                'roll_no': '24KN5A6105',
                'date_of_joining': '01-05-2026',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1dHtXXHHmAeYmGj8W-qZ86Xi2uboAjIiO',
                'completion_date': '02-04-2026'
            },
            {
                'timestamp': '02-05-2026 22:13',
                'email': 'nagalakshmivema555@gmail.com',
                'name': 'VEMA NAGALAKSHMI',
                'roll_no': '23KN1A61C8',
                'date_of_joining': '01-05-2026',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1M4fiBs2DwDKJpms7fQiHF7x4bfHQ1uNK',
                'completion_date': '02-04-2026'
            },
            {
                'timestamp': '02-10-2026 16:51',
                'email': 'hemanaidu630@gmail.com',
                'name': 'Kolagani Hema vishnu vardhani',
                'roll_no': '24KN1A6152',
                'date_of_joining': '12/27/2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=10fZWL3Sxt1bgo10yzrqUl9nzEty5GcmX',
                'completion_date': ''
            },
            {
                'timestamp': '02-10-2026 16:54',
                'email': 'tadikamallatripura@gmail.com',
                'name': 'Tadikamalla Bala Tripura Sundari',
                'roll_no': '24KN1A61B9',
                'date_of_joining': '12/28/2025',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1x7wq__dDrdwxf20Eh0jZeZaFB9hNeRwz',
                'completion_date': '02-02-2026'
            },
            {
                'timestamp': '02-10-2026 16:56',
                'email': 'madhulathakolli5@gmail.com',
                'name': 'Kolli Madhu Latha',
                'roll_no': '24KN1A6154',
                'date_of_joining': '01-05-2026',
                'assessment_completed': 'Yes',
                'certificate_link': 'https://drive.google.com/open?id=1AZReUZxkpk15dizS2n6D5FE4HjOubeFc',
                'completion_date': ''
            }
        ]

        def parse_timestamp(timestamp_str):
            """Parse timestamp string to datetime object."""
            try:
                return datetime.strptime(timestamp_str, '%m-%d-%Y %H:%M')
            except:
                try:
                    return datetime.strptime(timestamp_str, '%d-%m-%Y %H:%M')
                except:
                    return datetime.now()

        # Clear existing data
        Student.objects.all().delete()
        self.stdout.write(self.style.SUCCESS('✓ Cleared existing student records'))
        
        loaded = 0
        updated = 0
        
        for data in STUDENT_DATA:
            timestamp = parse_timestamp(data['timestamp'])
            
            student, created = Student.objects.update_or_create(
                roll_no=data['roll_no'],
                defaults={
                    'timestamp': timestamp,
                    'email': data['email'],
                    'name': data['name'],
                    'date_of_joining': data['date_of_joining'],
                    'assessment_completed': data['assessment_completed'],
                    'certificate_link': data['certificate_link'],
                    'completion_date': data['completion_date'] or None,
                }
            )
            
            if created:
                loaded += 1
                self.stdout.write(f'✓ Created: {student.roll_no} - {student.name}')
            else:
                updated += 1
                self.stdout.write(f'↻ Updated: {student.roll_no} - {student.name}')
        
        self.stdout.write('\n' + '=' * 60)
        self.stdout.write(self.style.SUCCESS('🎉 Data loading complete!'))
        self.stdout.write(f'   New records created: {loaded}')
        self.stdout.write(f'   Records updated: {updated}')
        self.stdout.write(f'   Total students in database: {Student.objects.count()}')
        self.stdout.write('=' * 60)
        
        # Display sample hypertext names
        self.stdout.write('\n📄 Sample Certificate Hypertext Names:')
        for student in Student.objects.all()[:5]:
            self.stdout.write(f'   • {student.get_certificate_hypertext_name()}')
