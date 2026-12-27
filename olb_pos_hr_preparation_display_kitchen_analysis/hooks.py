def post_init_hook(env):
    """The stage history already written gets the employee of its order."""
    env["pos.prep.stage.history"]._kitchen_fill_employee()
