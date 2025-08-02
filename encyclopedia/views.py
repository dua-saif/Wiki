from django.shortcuts import render

from . import util

from django.shortcuts import redirect

from django import forms

import markdown2




def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request,title):
    content=util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "Page not found."
        })
    html_content = markdown2.markdown(content)
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": html_content,
    })

def search(request):
    query = request.GET.get("q")
    entries = util.list_entries()

    # Exact match ( full names of the query)
    if query in entries:
        return redirect(f"/wiki/{query}")

    # For words like tho, ss, go to give hintb which page we want to open
    results = [entry for entry in entries if query.lower() in entry.lower()]
    return render(request, "encyclopedia/search.html", {
        "results": results,
        "query": query
    })
 
from django import forms

class NewPageForm(forms.Form):
    title = forms.CharField(label="Title")
    content = forms.CharField(widget=forms.Textarea, label="Content")

def create(request):
    if request.method == "POST":
        form = NewPageForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data["title"]
            content = form.cleaned_data["content"]
            if util.get_entry(title):
                return render(request, "encyclopedia/error.html", {
                    "message": "An entry with this title already exists."
                })
            util.save_entry(title, content)
            return redirect(f"/wiki/{title}")
    else:
        form = NewPageForm()

    return render(request, "encyclopedia/create.html", {
        "form": form
    })

def edit(request, title):
    if request.method == "POST":
        content = request.POST.get("content")
        util.save_entry(title, content)
        return redirect(f"/wiki/{title}")
    else:
        content = util.get_entry(title)
        if content is None:
            return render(request, "encyclopedia/error.html", {
                "message": "Page not found."
            })
        return render(request, "encyclopedia/edit.html", {
            "title": title,
            "content": content
        })
import random

def random_page(request):
    entries = util.list_entries()
    random_entry = random.choice(entries)
    return redirect(f"/wiki/{random_entry}")
