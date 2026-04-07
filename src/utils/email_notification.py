from airflow.utils.email import send_email

def success_email(context):
    ti = context['task_instance']
    send_email(
        to="dalejandro.ramirez.dev@gmail.com",
        subject=f"¡Éxito! Tarea {ti.task_id} completada",
        html_content=f"""
        <h2>{ti.task_id} exitoso!</h2>
        <p>La tarea <strong>{ti.task_id}</strong> se ha completado con éxito.</p>
        <p><strong>Fecha de ejecución:</strong> {context.get('data_interval_end')}</p>
        <p>Puedes revisar los <a href="{ti.log_url}">logs completos aquí</a>.</p>
        <p>¡Sigue así! ✅</p>
        """
    )
 
 
def failure_email(context):
    task_instance = context['task_instance']
    task_status = 'Failed'
    subject = f'Airflow Task {task_instance.task_id} {task_status}'
    body = f'The task {task_instance.task_id} completed with status : {task_status}. \n\n'\
        f'The task execution date is: {context["execution_date"]}\n'\
        f'Log url: {task_instance.log_url}\n\n'
    to_email = 'dalejandro.ramirez.dev@gmail.com' #recepient mail
    send_email(to = to_email, subject = subject, html_content = body)


def send_status_email(task_id, execution_date, status):

    subject = f"Airflow Task {task_id} - {status}"

    body = f"""
    Task: {task_id}
    Status: {status}
    Execution date: {execution_date}
    """

    send_email(
        to="dalejandro.ramirez.dev@gmail.com",
        subject=subject,
        html_content=body
    )