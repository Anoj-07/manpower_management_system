from django.shortcuts import render

from website_contents.selectors.about_selectors import get_active_abouts


def about_page(request):
    return render(request, "about/about.html", {"abouts": get_active_abouts()})