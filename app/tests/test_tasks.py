def test_tasks_list_response_403(anon_client):

    respose = anon_client.get("/tasks")
    assert respose.status_code == 403

def test_tasks_list_response_200(auth_client):

    respose = auth_client.get("/tasks")
    assert respose.status_code == 200
    assert  len(respose.json()) > 0 

def test_tasks_detail_response_200(auth_client,random_task):
    task_obj = random_task
    respose = auth_client.get(f"/tasks/{task_obj.id}")
    assert respose.status_code == 200
    
def test_tasks_detail_response_404(auth_client,):
    
    respose = auth_client.get("/tasks/10000")
    assert respose.status_code == 404
    


