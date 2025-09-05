from django.shortcuts import render
from django.views import View


# The Views we need would be...
# A view to upload the photoes, record the audio or write text of the calorie intake, perhaps like a Meal View
# Next a view that shows the current calculation
# A calendar view would be cool too..


# Create your views here.

class Home(View):
    def get(self, request, *args, **kwargs):
        context = {

        }
        return render(request, "core/meals.html", context)

    def post(self, request, *args, **kwargs):
        """Adding of meals"""
        context = {

        }
        return render(request, "core/meals.html", context)


class DeleteMeal(View):
    def post(self, request, *args, **kwargs):
        context = {

        }
        return render(request, "core/meals.html", context)


class UpdateMeal(View):
    def post(self, request, *args, **kwargs):
        context = {

        }
        return render(request, "core/meals.html", context)


class AskAI(View):
    def post(self, request, *args, **kwargs):
        context = {

        }
        return render(request, "core/meals.html", context)
