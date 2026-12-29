import pytest

from scripts.generate import declaration, parse_document


def test_official_html_types_and_returns():
    spec = parse_document("""
        <h4>November 22, 2026</h4><p><strong>Bot API 10.5</strong></p>
        <h4><a name="editmessagetext" href="#editmessagetext"></a>editMessageText</h4>
        <p>Use this method to edit a message. On success, the edited
        <a href="#message">Message</a> is returned; otherwise,
        <em>True</em> is returned.</p>
        <table><tr><th>Parameter</th><th>Type</th><th>Required</th><th>Description</th></tr>
        <tr><td>text</td><td>String</td><td>Yes</td><td>New text</td></tr>
        <tr><td>chat_id</td><td>Integer or String</td>
        <td>Optional</td><td>Chat</td></tr>
        </table>
        <h4>getUpdates</h4>
        <p>Returns an Array of <a href="#update">Update</a> objects.</p>
        <h4>Update</h4>
        <h4>Message</h4>
        <table>
        <tr><td>is_topic_message</td><td>True</td><td><em>Optional</em>. Topic</td></tr>
        </table>
        <h4>User</h4>
        <table>
        <tr><td>is_bot</td><td>Boolean</td><td><em>True</em>, if this is a bot</td></tr>
        </table>
        <h4>MaybeInaccessibleMessage</h4>
        <ul><li><a href="#message">Message</a></li>
        <li><a href="#inaccessiblemessage">InaccessibleMessage</a></li></ul>
        <h4>InaccessibleMessage</h4>
    """)
    assert spec.version == "10.5"
    assert spec.methods["getUpdates"].returns == ["Array of Update"]
    edit = spec.methods["editMessageText"]
    assert edit.returns == ["Message", "True"]
    assert [field.required for field in edit.fields] == [True, False]
    assert edit.fields[1].types == ["Integer", "String"]
    assert spec.types["MaybeInaccessibleMessage"].subtypes == [
        "Message",
        "InaccessibleMessage",
    ]
    (topic,) = spec.types["Message"].fields
    (bot,) = spec.types["User"].fields
    assert (
        declaration("Message", topic, {"True"})
        == "is_topic_message: Literal[True] | None = None"
    )
    assert declaration("User", bot, {"Boolean"}) == "is_bot: bool"


def test_mixed_album_and_emoji_markup():
    spec = parse_document("""
        <strong>Bot API 10.5</strong>
        <h4>sendMediaGroup</h4><p>Returns an Array of Message objects.</p>
        <table><tr><td>media</td><td>Array of <a href="#audio">Audio</a>,
        <a href="#photo">Photo</a> and <a href="#video">Video</a></td>
        <td>Yes</td><td>Media to send</td></tr></table>
        <h4>sendDice</h4><p>On success, the sent Message is returned.</p>
        <table><tr><td>emoji</td><td>String</td><td>Optional</td>
        <td>Defaults to “<img class="emoji" alt="&#127922;" />”.</td></tr></table>
        <h4>Message</h4>
    """)
    media = spec.methods["sendMediaGroup"].fields[0]
    assert declaration("sendMediaGroup", media, {"Audio", "Photo", "Video"}) == (
        "media: list[Audio | Photo | Video]"
    )
    assert spec.methods["sendDice"].fields[0].description == 'Defaults to "\U0001f3b2".'


def test_unrecognized_return_type_fails_generation():
    with pytest.raises(ValueError, match="getMe"):
        parse_document("<strong>Bot API 10.5</strong><h4>getMe</h4><p>New wording.</p>")
