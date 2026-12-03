"""The web page. You don't need to change this file in the tutorial."""

import logging

from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods, require_POST

from .agent import run_agent
from .db import save_expense
from .tools import validate_expense

MAX_MESSAGE_LENGTH = 300
logger = logging.getLogger(__name__)

def page(request, **context):
    return render(request, "tracker/index.html", {"max_length": MAX_MESSAGE_LENGTH, **context})

@require_http_methods(["GET", "POST"])
def index(request):
    if request.method == "GET":
        return page(request, saved=request.GET.get("saved"))

    message = request.POST.get("message", "").strip()
    if not message:
        return page(request, error="Type a message first.")
    if len(message) > MAX_MESSAGE_LENGTH:
        return page(request, error=f"Keep your message under {MAX_MESSAGE_LENGTH} characters.")

    try:
        result = run_agent(message)
    except Exception:
        logger.exception("The agent failed")
        return page(
            request,
            message=message,
            error="The agent couldn't answer. Check that Ollama is running and that "
            "your Atlas connection works. The terminal shows the details.",
        )
    return page(request, message=message, reply=result["reply"], proposal=result["proposal"])

@require_POST
def save(request):
    try:
        expense = validate_expense(
            request.POST.get("amount"),
            request.POST.get("category"),
            request.POST.get("description", ""),
        )
        save_expense(expense, request.POST.get("proposal_id", ""))
    except ValueError as error:
        return page(request, error=str(error))
    except Exception:
        logger.exception("Saving failed")
        return page(request, error="The expense wasn't saved. The terminal shows the details.")
    # Redirect, so that reloading the page doesn't send the form again.
    return redirect("/?saved=1")
