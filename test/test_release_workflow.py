from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.xfail(
    strict=True,
    raises=AssertionError,
    reason="TigreGotico/ovos-media-provider-radio-tuga#8",
)
def test_publish_alpha_receives_the_pypi_token():
    workflow = (ROOT / ".github/workflows/release_workflow.yml").read_text(encoding="utf-8")
    assert "PYPI_TOKEN: ${{ secrets.PYPI_TOKEN }}" in workflow
