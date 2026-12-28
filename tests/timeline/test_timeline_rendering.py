from django.template.loader import render_to_string


def render_timeline(text):
    return render_to_string(
        "incident.html",
        {"incident": {"report": "Example"}, "events": [{"text": text}]},
    )


def test_timeline_preserves_code_and_formats_surrounding_text():
    page = render_timeline(
        "Before\n<https://example.com|details>\n```@message\n  some code\n```\nAfter"
    )

    assert (
        'Before<br /><a class="govuk-link" href="https://example.com">details</a>'
        in page
    )
    assert "<pre><code>@message\n  some code\n</code></pre>" in page
    assert "<p>After</p>" in page


def test_timeline_renders_multiple_blocks_as_literal_text():
    page = render_timeline(
        "```<b>:smile:</b> <https://example.com>``` then "
        "```x &lt; y &amp;&amp; y &gt; 0```\u00a0"
    )

    assert (
        "<pre><code>&lt;b&gt;:smile:&lt;/b&gt; &lt;https://example.com&gt;</code></pre>"
        in page
    )
    assert "<p>then</p>" in page
    assert "<p>\u00a0</p>" not in page
    assert "<pre><code>x &lt; y &amp;&amp; y &gt; 0</code></pre>" in page


def test_incomplete_code_fence_stays_in_the_message():
    page = render_timeline("Before\n```unfinished")

    assert "Before<br />```unfinished" in page
