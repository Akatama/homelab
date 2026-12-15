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


def test_post_count(db, metadata):
    with db.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM blog_post")
        count = cursor.fetchone()[0]

    assert count == metadata["post_count"]


def test_category_count(db, metadata):
    with db.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM blog_category")
        count = cursor.fetchone()[0]

    assert count == metadata["category_count"]


def test_latest_post_id(db, metadata):
    with db.cursor() as cursor:
        cursor.execute("SELECT MAX(id) FROM blog_post")
        latest_id = cursor.fetchone()[0]

    assert latest_id == metadata["latest_post_id"]


def test_latest_post_title(db, metadata):
    with db.cursor() as cursor:
        cursor.execute("SELECT title FROM blog_post ORDER BY id DESC LIMIT 1")
        row = cursor.fetchone()

    assert (row[0] if row else None) == metadata["latest_post_title"]
