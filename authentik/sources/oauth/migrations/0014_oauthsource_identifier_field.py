from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("authentik_sources_oauth", "0013_useroauthsourceconnection_refresh_token"),
    ]

    operations = [
        migrations.AddField(
            model_name="oauthsource",
            name="identifier_field",
            field=models.CharField(
                blank=True,
                default="sub",
                help_text=(
                    'Field from the user profile response used as the unique upstream identifier. '
                    'For OpenID Connect providers this is usually "sub". '
                    'For some generic OAuth or Laravel-style profile endpoints this may be "id".'
                ),
                max_length=255,
                verbose_name="Identifier Field",
            ),
        ),
    ]
