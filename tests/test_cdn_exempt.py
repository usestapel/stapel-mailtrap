"""stapel-core's cdn.E003 must not flag TrappedEmail.attachments."""
import pytest

pytest.importorskip("stapel_core.django.cdn.checks")


def test_attachments_is_exempt_with_a_reason():
    from stapel_core.django.cdn.checks import unsanctioned_media_fields

    from stapel_mailtrap.models import TrappedEmail

    assert TrappedEmail.CDN_EXEMPT_FIELDS["attachments"].strip()
    assert unsanctioned_media_fields([TrappedEmail]) == []


def test_the_check_does_see_the_field_without_the_exemption(monkeypatch):
    from stapel_core.django.cdn.checks import unsanctioned_media_fields

    from stapel_mailtrap.models import TrappedEmail

    monkeypatch.setattr(TrappedEmail, "CDN_EXEMPT_FIELDS", {})
    assert [f.name for _m, f, _e in unsanctioned_media_fields([TrappedEmail])] == ["attachments"]
