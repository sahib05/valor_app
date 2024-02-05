from django_openai_assistant.assistant import assistantTask 
from celery import shared_task
from django.http import HttpResponse
def test_assistant(request):
    prompt = request.GET.get('prompt')
    task = assistantTask(assistantName="Webscrape_assistant" , tools=['website_scrapper'] , completionCall = "task_assistant.test:afterRunFunction")
    task.prompt = prompt
    task.createRun()
    return HttpResponse("200")
 
@shared_task(Name="This will be called once the run is complete") 
def after_runFunction(taskID):
    task = assistantTask(run_id = taskID)
    if task.status == 'completed': ## check to make sure it is completed not failed or something else
        print(task.markdownResponse())
    else:
        print('run failed')