def test_required_tables(db):
    required = {
        "blog_post",
        "blog_category",
        "blog_post_categories",
        "about_me_aboutme",
        "resume_resume",
        "django_migrations",
    }

    with db.cursor() as cursor:
        cursor.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
              AND table_type = 'BASE TABLE'
        """)

        actual = {row[0] for row in cursor.fetchall()}

    assert required <= actual, f"Missing tables: {required - actual}"
