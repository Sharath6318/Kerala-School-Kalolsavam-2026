from django.shortcuts import render

from django.views.generic import View

from django.http import JsonResponse

class StagesView(View):

    def get(self, request, *args, **kwargs):

        data = {
            "stages": [
                {"id": 1, "stage_name": "Main Stage", "venue": "Thrissur Thekkinkad Maidan", "capacity": 800},
                {"id": 2, "stage_name": "Mini Stage", "venue": "Thrissur Thekkinkad Maidan", "capacity": 300},
                {"id": 3, "stage_name": "Open Stage", "venue": "Thrissur Thekkinkad Maidan", "capacity": 400}
            ]
        }

        return JsonResponse(data)
    
class ProgramsView(View):
    
    def get(self, request, *args, **kwargs):

        data = {
                "programs": [
                    {"id": 1, "program_name": "Classical Dance", "category": "Senior", "stage": "Main Stage", "date": "2026-01-14"},
                    {"id": 2, "program_name": "Poetry Recitation", "category": "Junior", "stage": "Mini Stage", "date": "2026-01-15"}
                ]
            }

        return JsonResponse(data)
    
class ParticipantsView(View):
    
    def get(self, request, *args, **kwargs):

        data = {
                "participants": [
                    {"id": 1, "student_name": "Anjali", "school_name": "Govt HSS Thrissur", "program": "Classical Dance", "category": "Senior"},
                    {"id": 2, "student_name": "Rahul", "school_name": "St Joseph HSS Thrissur", "program": "Poetry Recitation", "category": "Junior"}
                ]
            }

        return JsonResponse(data)
    
class SeheduleView(View):
    
    def get(self, request, *args, **kwargs):

        data = {
            "schedule": [
                {"date": "2026-01-14", "stage": "Main Stage", "programs": ["Classical Dance", "Group Song"]},
                {"date": "2026-01-15", "stage": "Mini Stage", "programs": ["Poetry Recitation", "Mono Act"]}
            ]
        }

        return JsonResponse(data)
    
class ResultView(View):
    
    def get(self, request, *args, **kwargs):

        data = {
            "results": [
                {"program": "Classical Dance", "first_place": "Anjali", "school": "Govt HSS Thrissur", "points": 10},
                {"program": "Poetry Recitation", "first_place": "Rahul", "school": "St Joseph HSS Thrissur", "points": 8}
            ]
        }

        return JsonResponse(data)
    
class PointTableView(View):
    
    def get(self, request, *args, **kwargs):

        data = {
            "points_table": [
                {"rank": 1, "school_name": "Govt HSS Thrissur", "total_points": 18},
                {"rank": 2, "school_name": "St Joseph HSS Thrissur", "total_points": 8}
            ]
        }

        return JsonResponse(data)
    
