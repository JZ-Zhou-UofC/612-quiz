import textwrap


dag_doc = textwrap.dedent(
    """\
    # DAG Documentation
    #### Team: ENSF 612
    This is a simple DAG to demonstrate documentation capabilities in Airflow.
    You can document your DAG using the attributes `doc_md` (markdown),
    `doc` (plain text), `doc_rst`, `doc_json`, `doc_yaml` which gets
    rendered in the UI's DAG Details page.
    """
)   
task_1_doc = textwrap.dedent(
        """\
    #### Task Documentation
    ##### Team: ENSF 612

    You can document your task using the attributes `doc_md` (markdown),
    `doc` (plain text), `doc_rst`, `doc_json`, `doc_yaml` which gets
    rendered in the UI's Task Instance Details page.
    ![img](https://imgs.xkcd.com/comics/fixing_problems.png)
    **Image Credit:** Randall Munroe, [XKCD](https://xkcd.com/license.html)
    """
    )

