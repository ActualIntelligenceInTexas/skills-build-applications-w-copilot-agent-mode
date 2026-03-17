from django.core.management.base import BaseCommand
from django.conf import settings

from octofit_tracker.models import User, Team, Activity, Leaderboard, Workout

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        # Delete existing data
        User.objects.all().delete()
        Team.objects.all().delete()
        Activity.objects.all().delete()
        Leaderboard.objects.all().delete()
        Workout.objects.all().delete()

        # Create teams
        marvel = Team.objects.create(name='Marvel')
        dc = Team.objects.create(name='DC')

        # Create users
        users = [
            User(email='ironman@marvel.com', name='Iron Man', team='Marvel'),
            User(email='captain@marvel.com', name='Captain America', team='Marvel'),
            User(email='batman@dc.com', name='Batman', team='DC'),
            User(email='superman@dc.com', name='Superman', team='DC'),
        ]
        for user in users:
            user.save()

        # Create activities
        activities = [
            Activity(user='Iron Man', activity_type='Running', points=100),
            Activity(user='Captain America', activity_type='Cycling', points=80),
            Activity(user='Batman', activity_type='Swimming', points=90),
            Activity(user='Superman', activity_type='Flying', points=120),
        ]
        for activity in activities:
            activity.save()

        # Create leaderboard
        Leaderboard.objects.create(team='Marvel', points=180)
        Leaderboard.objects.create(team='DC', points=210)

        # Create workouts
        workouts = [
            Workout(name='Pushups', difficulty='Easy'),
            Workout(name='Pullups', difficulty='Medium'),
            Workout(name='Squats', difficulty='Hard'),
        ]
        for workout in workouts:
            workout.save()

        self.stdout.write(self.style.SUCCESS('octofit_db database populated with test data'))
