# Telegram Bot API 10.5，由 scripts/generate.py 生成。
from typing import Literal, Annotated
from pathlib import Path
from typing_extensions import TypeAliasType

from pydantic import Field, BaseModel, ConfigDict

ParseMode = Literal["MarkdownV2", "Markdown", "HTML"]
InputFile = bytes | Path | tuple[str, bytes]
DiceEmoji = Literal["🎲", "🎯", "🏀", "⚽", "🎳", "🎰"]
ChatActionType = Literal[
    "typing",
    "upload_photo",
    "record_video",
    "upload_video",
    "record_voice",
    "upload_voice",
    "upload_document",
    "choose_sticker",
    "find_location",
    "record_video_note",
    "upload_video_note",
]


class User(BaseModel):
    id: int
    is_bot: bool
    first_name: str
    last_name: str | None = None
    username: str | None = None
    language_code: str | None = None
    is_premium: Literal[True] | None = None
    added_to_attachment_menu: Literal[True] | None = None


class DirectMessagesTopic(BaseModel):
    topic_id: int
    user: User | None = None


class Chat(BaseModel):
    id: int
    type: Literal["private", "group", "supergroup", "channel"]
    title: str | None = None
    username: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    is_forum: Literal[True] | None = None
    is_direct_messages: Literal[True] | None = None


class MessageOriginUser(BaseModel):
    type: Literal["user"] = "user"
    date: int
    sender_user: User


class MessageOriginHiddenUser(BaseModel):
    type: Literal["hidden_user"] = "hidden_user"
    date: int
    sender_user_name: str


class MessageOriginChat(BaseModel):
    type: Literal["chat"] = "chat"
    date: int
    sender_chat: Chat
    author_signature: str | None = None


class MessageOriginChannel(BaseModel):
    type: Literal["channel"] = "channel"
    date: int
    chat: Chat
    message_id: int
    author_signature: str | None = None


MessageOrigin = (
    MessageOriginUser
    | MessageOriginHiddenUser
    | MessageOriginChat
    | MessageOriginChannel
)


class LinkPreviewOptions(BaseModel):
    is_disabled: bool | None = None
    url: str | None = None
    prefer_small_media: bool | None = None
    prefer_large_media: bool | None = None
    show_above_text: bool | None = None


class PhotoSize(BaseModel):
    file_id: str
    file_unique_id: str
    width: int
    height: int
    file_size: int | None = None


class Animation(BaseModel):
    file_id: str
    file_unique_id: str
    width: int
    height: int
    duration: int
    thumbnail: PhotoSize | None = None
    file_name: str | None = None
    mime_type: str | None = None
    file_size: int | None = None


class Audio(BaseModel):
    file_id: str
    file_unique_id: str
    duration: int
    performer: str | None = None
    title: str | None = None
    file_name: str | None = None
    mime_type: str | None = None
    file_size: int | None = None
    thumbnail: PhotoSize | None = None


class Document(BaseModel):
    file_id: str
    file_unique_id: str
    thumbnail: PhotoSize | None = None
    file_name: str | None = None
    mime_type: str | None = None
    file_size: int | None = None


class LivePhoto(BaseModel):
    photo: list[PhotoSize] | None = None
    file_id: str
    file_unique_id: str
    width: int
    height: int
    duration: int
    mime_type: str | None = None
    file_size: int | None = None


class PaidMediaLivePhoto(BaseModel):
    type: Literal["live_photo"] = "live_photo"
    live_photo: LivePhoto


class PaidMediaPhoto(BaseModel):
    type: Literal["photo"] = "photo"
    photo: list[PhotoSize]


class PaidMediaPreview(BaseModel):
    type: Literal["preview"] = "preview"
    width: int | None = None
    height: int | None = None
    duration: int | None = None


class VideoQuality(BaseModel):
    file_id: str
    file_unique_id: str
    width: int
    height: int
    codec: Literal["h264", "h265", "av01"]
    file_size: int | None = None


class Video(BaseModel):
    file_id: str
    file_unique_id: str
    width: int
    height: int
    duration: int
    thumbnail: PhotoSize | None = None
    cover: list[PhotoSize] | None = None
    start_timestamp: int | None = None
    qualities: list[VideoQuality] | None = None
    file_name: str | None = None
    mime_type: str | None = None
    file_size: int | None = None


class PaidMediaVideo(BaseModel):
    type: Literal["video"] = "video"
    video: Video


PaidMedia = PaidMediaLivePhoto | PaidMediaPhoto | PaidMediaPreview | PaidMediaVideo


class PaidMediaInfo(BaseModel):
    star_count: int
    paid_media: list[PaidMedia]


class File(BaseModel):
    file_id: str
    file_unique_id: str
    file_size: int | None = None
    file_path: str | None = None


class MaskPosition(BaseModel):
    point: Literal["forehead", "eyes", "mouth", "chin"]
    x_shift: float
    y_shift: float
    scale: float


class Sticker(BaseModel):
    file_id: str
    file_unique_id: str
    type: Literal["regular", "mask", "custom_emoji"]
    width: int
    height: int
    is_animated: bool
    is_video: bool
    thumbnail: PhotoSize | None = None
    emoji: str | None = None
    set_name: str | None = None
    premium_animation: File | None = None
    mask_position: MaskPosition | None = None
    custom_emoji_id: str | None = None
    needs_repainting: Literal[True] | None = None
    file_size: int | None = None


class Story(BaseModel):
    chat: Chat
    id: int


class VideoNote(BaseModel):
    file_id: str
    file_unique_id: str
    length: int
    duration: int
    thumbnail: PhotoSize | None = None
    file_size: int | None = None


class Voice(BaseModel):
    file_id: str
    file_unique_id: str
    duration: int
    mime_type: str | None = None
    file_size: int | None = None


class Widget(BaseModel):
    id: str | None = None
    width: int | None = None
    height: int | None = None
    html: str
    public_data: str | None = None
    chat_data: str | None = None


class MessageEntity(BaseModel):
    type: Literal[
        "mention",
        "hashtag",
        "cashtag",
        "bot_command",
        "url",
        "email",
        "phone_number",
        "bank_card_number",
        "ton_address",
        "bold",
        "italic",
        "underline",
        "strikethrough",
        "spoiler",
        "blockquote",
        "expandable_blockquote",
        "code",
        "pre",
        "text_link",
        "text_mention",
        "custom_emoji",
        "date_time",
    ]
    offset: int
    length: int
    url: str | None = None
    user: User | None = None
    language: str | None = None
    custom_emoji_id: str | None = None
    unix_time: int | None = None
    date_time_format: str | None = None


class ChecklistTask(BaseModel):
    id: int
    text: str
    text_entities: list[MessageEntity] | None = None
    completed_by_user: User | None = None
    completed_by_chat: Chat | None = None
    completion_date: int | None = None


class Checklist(BaseModel):
    title: str
    title_entities: list[MessageEntity] | None = None
    tasks: list[ChecklistTask]
    others_can_add_tasks: Literal[True] | None = None
    others_can_mark_tasks_as_done: Literal[True] | None = None


class Contact(BaseModel):
    phone_number: str
    first_name: str
    last_name: str | None = None
    user_id: int | None = None
    vcard: str | None = None


class Dice(BaseModel):
    emoji: DiceEmoji
    value: int


class Game(BaseModel):
    title: str
    description: str
    photo: list[PhotoSize]
    text: str | None = None
    text_entities: list[MessageEntity] | None = None
    animation: Animation | None = None


class Giveaway(BaseModel):
    chats: list[Chat]
    winners_selection_date: int
    winner_count: int
    only_new_members: Literal[True] | None = None
    has_public_winners: Literal[True] | None = None
    prize_description: str | None = None
    country_codes: list[str] | None = None
    prize_star_count: int | None = None
    premium_subscription_month_count: int | None = None


class GiveawayWinners(BaseModel):
    chat: Chat
    giveaway_message_id: int
    winners_selection_date: int
    winner_count: int
    winners: list[User]
    additional_chat_count: int | None = None
    prize_star_count: int | None = None
    premium_subscription_month_count: int | None = None
    unclaimed_prize_count: int | None = None
    only_new_members: Literal[True] | None = None
    was_refunded: Literal[True] | None = None
    prize_description: str | None = None


class Invoice(BaseModel):
    title: str
    description: str
    start_parameter: str
    currency: str
    total_amount: int


class Location(BaseModel):
    latitude: float
    longitude: float
    horizontal_accuracy: float | None = None
    live_period: int | None = None
    heading: int | None = None
    proximity_alert_radius: int | None = None


class Link(BaseModel):
    url: str


class Venue(BaseModel):
    location: Location
    title: str
    address: str
    foursquare_id: str | None = None
    foursquare_type: str | None = None
    google_place_id: str | None = None
    google_place_type: str | None = None


class PollMedia(BaseModel):
    animation: Animation | None = None
    audio: Audio | None = None
    document: Document | None = None
    link: Link | None = None
    live_photo: LivePhoto | None = None
    location: Location | None = None
    photo: list[PhotoSize] | None = None
    sticker: Sticker | None = None
    venue: Venue | None = None
    video: Video | None = None


class PollOption(BaseModel):
    persistent_id: str
    text: str
    text_entities: list[MessageEntity] | None = None
    media: PollMedia | None = None
    voter_count: int
    added_by_user: User | None = None
    added_by_chat: Chat | None = None
    addition_date: int | None = None


class Poll(BaseModel):
    id: str
    question: str
    question_entities: list[MessageEntity] | None = None
    options: list[PollOption]
    total_voter_count: int
    is_closed: bool
    is_anonymous: bool
    type: Literal["regular", "quiz"]
    allows_multiple_answers: bool
    allows_revoting: bool
    members_only: bool
    country_codes: list[str] | None = None
    correct_option_ids: list[int] | None = None
    explanation: str | None = None
    explanation_entities: list[MessageEntity] | None = None
    explanation_media: PollMedia | None = None
    open_period: int | None = None
    close_date: int | None = None
    description: str | None = None
    description_entities: list[MessageEntity] | None = None
    media: PollMedia | None = None


class ExternalReplyInfo(BaseModel):
    origin: MessageOrigin
    chat: Chat | None = None
    message_id: int | None = None
    link_preview_options: LinkPreviewOptions | None = None
    animation: Animation | None = None
    audio: Audio | None = None
    document: Document | None = None
    live_photo: LivePhoto | None = None
    paid_media: PaidMediaInfo | None = None
    photo: list[PhotoSize] | None = None
    sticker: Sticker | None = None
    story: Story | None = None
    video: Video | None = None
    video_note: VideoNote | None = None
    voice: Voice | None = None
    widget: Widget | None = None
    has_media_spoiler: Literal[True] | None = None
    checklist: Checklist | None = None
    contact: Contact | None = None
    dice: Dice | None = None
    game: Game | None = None
    giveaway: Giveaway | None = None
    giveaway_winners: GiveawayWinners | None = None
    invoice: Invoice | None = None
    location: Location | None = None
    poll: Poll | None = None
    venue: Venue | None = None


class RichTextBold(BaseModel):
    type: Literal["bold"] = "bold"
    text: "RichText"


class RichTextItalic(BaseModel):
    type: Literal["italic"] = "italic"
    text: "RichText"


class RichTextUnderline(BaseModel):
    type: Literal["underline"] = "underline"
    text: "RichText"


class RichTextStrikethrough(BaseModel):
    type: Literal["strikethrough"] = "strikethrough"
    text: "RichText"


class RichTextSpoiler(BaseModel):
    type: Literal["spoiler"] = "spoiler"
    text: "RichText"


class RichTextDateTime(BaseModel):
    type: Literal["date_time"] = "date_time"
    text: "RichText"
    unix_time: int
    date_time_format: str


class RichTextTextMention(BaseModel):
    type: Literal["text_mention"] = "text_mention"
    text: "RichText"
    user: User


class RichTextSubscript(BaseModel):
    type: Literal["subscript"] = "subscript"
    text: "RichText"


class RichTextSuperscript(BaseModel):
    type: Literal["superscript"] = "superscript"
    text: "RichText"


class RichTextMarked(BaseModel):
    type: Literal["marked"] = "marked"
    text: "RichText"


class RichTextCode(BaseModel):
    type: Literal["code"] = "code"
    text: "RichText"


class RichTextCustomEmoji(BaseModel):
    type: Literal["custom_emoji"] = "custom_emoji"
    custom_emoji_id: str
    alternative_text: str


class RichTextMathematicalExpression(BaseModel):
    type: Literal["mathematical_expression"] = "mathematical_expression"
    expression: str


class RichTextUrl(BaseModel):
    type: Literal["url"] = "url"
    text: "RichText"
    url: str


class RichTextEmailAddress(BaseModel):
    type: Literal["email_address"] = "email_address"
    text: "RichText"
    email_address: str


class RichTextPhoneNumber(BaseModel):
    type: Literal["phone_number"] = "phone_number"
    text: "RichText"
    phone_number: str


class RichTextBankCardNumber(BaseModel):
    type: Literal["bank_card_number"] = "bank_card_number"
    text: "RichText"
    bank_card_number: str


class RichTextTonAddress(BaseModel):
    type: Literal["ton_address"] = "ton_address"
    text: "RichText"
    address: str


class RichTextMention(BaseModel):
    type: Literal["mention"] = "mention"
    text: "RichText"
    username: str


class RichTextHashtag(BaseModel):
    type: Literal["hashtag"] = "hashtag"
    text: "RichText"
    hashtag: str


class RichTextCashtag(BaseModel):
    type: Literal["cashtag"] = "cashtag"
    text: "RichText"
    cashtag: str


class RichTextBotCommand(BaseModel):
    type: Literal["bot_command"] = "bot_command"
    text: "RichText"
    bot_command: str


class WebAppInfo(BaseModel):
    url: str


class LoginUrl(BaseModel):
    url: str
    forward_text: str | None = None
    bot_username: str | None = None
    request_write_access: bool | None = None


class SwitchInlineQueryChosenChat(BaseModel):
    query: str | None = None
    allow_user_chats: bool | None = None
    allow_bot_chats: bool | None = None
    allow_group_chats: bool | None = None
    allow_channel_chats: bool | None = None


class CopyTextButton(BaseModel):
    text: str


class DisabledButton(BaseModel):
    pass


class RichMessageButton(BaseModel):
    text: "RichText"
    style: Literal["danger", "success", "primary", "link"] | None = None
    url: str | None = None
    callback_data: str | None = None
    web_app: WebAppInfo | None = None
    login_url: LoginUrl | None = None
    switch_inline_query: str | None = None
    switch_inline_query_current_chat: str | None = None
    switch_inline_query_chosen_chat: SwitchInlineQueryChosenChat | None = None
    copy_text: CopyTextButton | None = None
    disabled: DisabledButton | None = None


class RichTextButton(BaseModel):
    type: Literal["button"] = "button"
    button: RichMessageButton


class RichTextAnchor(BaseModel):
    type: Literal["anchor"] = "anchor"
    name: str


class RichTextAnchorLink(BaseModel):
    type: Literal["anchor_link"] = "anchor_link"
    text: "RichText"
    anchor_name: str


class RichTextReference(BaseModel):
    type: Literal["reference"] = "reference"
    text: "RichText"
    name: str


class RichTextReferenceLink(BaseModel):
    type: Literal["reference_link"] = "reference_link"
    text: "RichText"
    reference_name: str


RichTextList = TypeAliasType("RichTextList", list["RichText"])
RichTextElement = Annotated[
    RichTextBold
    | RichTextItalic
    | RichTextUnderline
    | RichTextStrikethrough
    | RichTextSpoiler
    | RichTextDateTime
    | RichTextTextMention
    | RichTextSubscript
    | RichTextSuperscript
    | RichTextMarked
    | RichTextCode
    | RichTextCustomEmoji
    | RichTextMathematicalExpression
    | RichTextUrl
    | RichTextEmailAddress
    | RichTextPhoneNumber
    | RichTextBankCardNumber
    | RichTextTonAddress
    | RichTextMention
    | RichTextHashtag
    | RichTextCashtag
    | RichTextBotCommand
    | RichTextButton
    | RichTextAnchor
    | RichTextAnchorLink
    | RichTextReference
    | RichTextReferenceLink,
    Field(discriminator="type"),
]
RichText = str | RichTextList | RichTextElement


class TextQuote(BaseModel):
    text: str
    entities: list[MessageEntity] | None = None
    rich_texts: list[RichText] | None = None
    position: int
    is_manual: Literal[True] | None = None


class SuggestedPostPrice(BaseModel):
    currency: Literal["XTR", "TON"]
    amount: int


class SuggestedPostInfo(BaseModel):
    state: Literal["pending", "approved", "declined"]
    price: SuggestedPostPrice | None = None
    send_date: int | None = None


class RichBlockParagraph(BaseModel):
    type: Literal["paragraph"] = "paragraph"
    text: RichText


class RichBlockSectionHeading(BaseModel):
    type: Literal["heading"] = "heading"
    text: RichText
    size: int


class RichBlockPreformatted(BaseModel):
    type: Literal["pre"] = "pre"
    text: RichText
    language: str | None = None


class RichBlockFooter(BaseModel):
    type: Literal["footer"] = "footer"
    text: RichText


class RichBlockDivider(BaseModel):
    type: Literal["divider"] = "divider"


class RichBlockMathematicalExpression(BaseModel):
    type: Literal["mathematical_expression"] = "mathematical_expression"
    expression: str


class RichBlockAnchor(BaseModel):
    type: Literal["anchor"] = "anchor"
    name: str


class RichBlockListItem(BaseModel):
    label: str
    blocks: "list[RichBlock]"
    has_checkbox: Literal[True] | None = None
    is_checked: Literal[True] | None = None
    value: int | None = None
    type: Literal["a", "A", "i", "I", "1"] | None = None


class RichBlockList(BaseModel):
    type: Literal["list"] = "list"
    items: list[RichBlockListItem]


class RichBlockBlockQuotation(BaseModel):
    type: Literal["blockquote"] = "blockquote"
    blocks: "list[RichBlock]"
    credit: RichText | None = None


class RichBlockExpandableBlockQuotation(BaseModel):
    type: Literal["expandable_blockquote"] = "expandable_blockquote"
    blocks: "list[RichBlock]"
    credit: RichText | None = None


class RichBlockPullQuotation(BaseModel):
    type: Literal["pullquote"] = "pullquote"
    text: RichText
    credit: RichText | None = None


class RichBlockCaption(BaseModel):
    text: RichText
    credit: RichText | None = None


class RichBlockCollage(BaseModel):
    type: Literal["collage"] = "collage"
    blocks: "list[RichBlock]"
    caption: RichBlockCaption | None = None


class RichBlockSlideshow(BaseModel):
    type: Literal["slideshow"] = "slideshow"
    blocks: "list[RichBlock]"
    caption: RichBlockCaption | None = None


class RichBlockTableCell(BaseModel):
    text: RichText | None = None
    is_header: Literal[True] | None = None
    colspan: int | None = None
    rowspan: int | None = None
    align: Literal["left", "center", "right"]
    valign: Literal["top", "middle", "bottom"]


class RichBlockTable(BaseModel):
    type: Literal["table"] = "table"
    cells: list[list[RichBlockTableCell]]
    is_bordered: Literal[True] | None = None
    is_striped: Literal[True] | None = None
    is_compact: Literal[True] | None = None
    caption: RichText | None = None


class RichBlockDetails(BaseModel):
    type: Literal["details"] = "details"
    summary: RichText
    blocks: "list[RichBlock]"
    is_open: Literal[True] | None = None


class RichBlockMap(BaseModel):
    type: Literal["map"] = "map"
    location: Location
    zoom: int
    width: int
    height: int
    caption: RichBlockCaption | None = None


class RichBlockButtons(BaseModel):
    type: Literal["buttons"] = "buttons"
    buttons: list[RichMessageButton]
    align: Literal["left", "center", "right"] | None = None


class RichBlockAnimation(BaseModel):
    type: Literal["animation"] = "animation"
    animation: Animation
    has_spoiler: Literal[True] | None = None
    caption: RichBlockCaption | None = None


class RichBlockAudio(BaseModel):
    type: Literal["audio"] = "audio"
    audio: Audio
    caption: RichBlockCaption | None = None


class RichBlockDocument(BaseModel):
    type: Literal["document"] = "document"
    document: Document
    caption: RichBlockCaption | None = None


class RichBlockPhoto(BaseModel):
    type: Literal["photo"] = "photo"
    photo: list[PhotoSize]
    has_spoiler: Literal[True] | None = None
    caption: RichBlockCaption | None = None


class RichBlockVideo(BaseModel):
    type: Literal["video"] = "video"
    video: Video
    has_spoiler: Literal[True] | None = None
    caption: RichBlockCaption | None = None


class RichBlockVoiceNote(BaseModel):
    type: Literal["voice_note"] = "voice_note"
    voice_note: Voice
    caption: RichBlockCaption | None = None


class RichBlockThinking(BaseModel):
    type: Literal["thinking"] = "thinking"
    text: RichText


RichBlock = Annotated[
    RichBlockParagraph
    | RichBlockSectionHeading
    | RichBlockPreformatted
    | RichBlockFooter
    | RichBlockDivider
    | RichBlockMathematicalExpression
    | RichBlockAnchor
    | RichBlockList
    | RichBlockBlockQuotation
    | RichBlockExpandableBlockQuotation
    | RichBlockPullQuotation
    | RichBlockCollage
    | RichBlockSlideshow
    | RichBlockTable
    | RichBlockDetails
    | RichBlockMap
    | RichBlockButtons
    | RichBlockAnimation
    | RichBlockAudio
    | RichBlockDocument
    | RichBlockPhoto
    | RichBlockVideo
    | RichBlockVoiceNote
    | RichBlockThinking,
    Field(discriminator="type"),
]


class RichMessage(BaseModel):
    blocks: list[RichBlock]
    is_rtl: bool | None = None


class ChatOwnerLeft(BaseModel):
    new_owner: User | None = None


class ChatOwnerChanged(BaseModel):
    new_owner: User


class MessageAutoDeleteTimerChanged(BaseModel):
    message_auto_delete_time: int


class InaccessibleMessage(BaseModel):
    chat: Chat
    message_id: int
    date: Literal[0] = 0


class ShippingAddress(BaseModel):
    country_code: str
    state: str
    city: str
    street_line1: str
    street_line2: str
    post_code: str


class OrderInfo(BaseModel):
    name: str | None = None
    phone_number: str | None = None
    email: str | None = None
    shipping_address: ShippingAddress | None = None


class SuccessfulPayment(BaseModel):
    currency: str
    total_amount: int
    invoice_payload: str
    subscription_expiration_date: int | None = None
    is_recurring: Literal[True] | None = None
    is_first_recurring: Literal[True] | None = None
    shipping_option_id: str | None = None
    order_info: OrderInfo | None = None
    telegram_payment_charge_id: str
    provider_payment_charge_id: str


class RefundedPayment(BaseModel):
    currency: Literal["XTR"]
    total_amount: int
    invoice_payload: str
    telegram_payment_charge_id: str
    provider_payment_charge_id: str | None = None


class SharedUser(BaseModel):
    user_id: int
    first_name: str | None = None
    last_name: str | None = None
    username: str | None = None
    photo: list[PhotoSize] | None = None


class UsersShared(BaseModel):
    request_id: int
    users: list[SharedUser]


class ChatShared(BaseModel):
    request_id: int
    chat_id: int
    title: str | None = None
    username: str | None = None
    photo: list[PhotoSize] | None = None


class GiftBackground(BaseModel):
    center_color: int
    edge_color: int
    text_color: int


class Gift(BaseModel):
    id: str
    sticker: Sticker
    star_count: int
    upgrade_star_count: int | None = None
    is_premium: Literal[True] | None = None
    has_colors: Literal[True] | None = None
    total_count: int | None = None
    remaining_count: int | None = None
    personal_total_count: int | None = None
    personal_remaining_count: int | None = None
    background: GiftBackground | None = None
    unique_gift_variant_count: int | None = None
    publisher_chat: Chat | None = None


class GiftInfo(BaseModel):
    gift: Gift
    owned_gift_id: str | None = None
    convert_star_count: int | None = None
    prepaid_upgrade_star_count: int | None = None
    is_upgrade_separate: Literal[True] | None = None
    can_be_upgraded: Literal[True] | None = None
    text: str | None = None
    entities: list[MessageEntity] | None = None
    is_private: Literal[True] | None = None
    unique_gift_number: int | None = None


class UniqueGiftModel(BaseModel):
    name: str
    sticker: Sticker
    rarity_per_mille: int
    rarity: Literal["uncommon", "rare", "epic", "legendary"] | None = None


class UniqueGiftSymbol(BaseModel):
    name: str
    sticker: Sticker
    rarity_per_mille: int


class UniqueGiftBackdropColors(BaseModel):
    center_color: int
    edge_color: int
    symbol_color: int
    text_color: int


class UniqueGiftBackdrop(BaseModel):
    name: str
    colors: UniqueGiftBackdropColors
    rarity_per_mille: int


class UniqueGiftColors(BaseModel):
    # Pydantic 2.7–2.9 默认保留整个 model_ 前缀。
    model_config = ConfigDict(protected_namespaces=("model_validate", "model_dump"))
    model_custom_emoji_id: str
    symbol_custom_emoji_id: str
    light_theme_main_color: int
    light_theme_other_colors: list[int]
    dark_theme_main_color: int
    dark_theme_other_colors: list[int]


class UniqueGift(BaseModel):
    gift_id: str
    base_name: str
    name: str
    number: int
    model: UniqueGiftModel
    symbol: UniqueGiftSymbol
    backdrop: UniqueGiftBackdrop
    is_premium: Literal[True] | None = None
    is_burned: Literal[True] | None = None
    is_from_blockchain: Literal[True] | None = None
    colors: UniqueGiftColors | None = None
    publisher_chat: Chat | None = None


class UniqueGiftInfo(BaseModel):
    gift: UniqueGift
    origin: Literal["upgrade", "transfer", "resale", "gifted_upgrade", "offer"]
    text: str | None = None
    entities: list[MessageEntity] | None = None
    is_private: Literal[True] | None = None
    last_resale_currency: Literal["XTR", "TON"] | None = None
    last_resale_amount: int | None = None
    owned_gift_id: str | None = None
    transfer_star_count: int | None = None
    next_transfer_date: int | None = None


class WriteAccessAllowed(BaseModel):
    from_request: bool | None = None
    web_app_name: str | None = None
    from_attachment_menu: bool | None = None
    inviter: User | None = None


class PassportFile(BaseModel):
    file_id: str
    file_unique_id: str
    file_size: int
    file_date: int


class EncryptedPassportElement(BaseModel):
    type: Literal[
        "personal_details",
        "passport",
        "driver_license",
        "identity_card",
        "internal_passport",
        "address",
        "utility_bill",
        "bank_statement",
        "rental_agreement",
        "passport_registration",
        "temporary_registration",
        "phone_number",
        "email",
    ]
    data: str | None = None
    phone_number: str | None = None
    email: str | None = None
    files: list[PassportFile] | None = None
    front_side: PassportFile | None = None
    reverse_side: PassportFile | None = None
    selfie: PassportFile | None = None
    translation: list[PassportFile] | None = None
    hash: str


class EncryptedCredentials(BaseModel):
    data: str
    hash: str
    secret: str


class PassportData(BaseModel):
    data: list[EncryptedPassportElement]
    credentials: EncryptedCredentials


class ProximityAlertTriggered(BaseModel):
    traveler: User
    watcher: User
    distance: int


class ChatBoostAdded(BaseModel):
    boost_count: int


class BackgroundFillSolid(BaseModel):
    type: Literal["solid"] = "solid"
    color: int


class BackgroundFillGradient(BaseModel):
    type: Literal["gradient"] = "gradient"
    top_color: int
    bottom_color: int
    rotation_angle: int


class BackgroundFillFreeformGradient(BaseModel):
    type: Literal["freeform_gradient"] = "freeform_gradient"
    colors: list[int]


BackgroundFill = (
    BackgroundFillSolid | BackgroundFillGradient | BackgroundFillFreeformGradient
)


class BackgroundTypeFill(BaseModel):
    type: Literal["fill"] = "fill"
    fill: BackgroundFill
    dark_theme_dimming: int


class BackgroundTypeWallpaper(BaseModel):
    type: Literal["wallpaper"] = "wallpaper"
    document: Document
    dark_theme_dimming: int
    is_blurred: Literal[True] | None = None
    is_moving: Literal[True] | None = None


class BackgroundTypePattern(BaseModel):
    type: Literal["pattern"] = "pattern"
    document: Document
    fill: BackgroundFill
    intensity: int
    is_inverted: Literal[True] | None = None
    is_moving: Literal[True] | None = None


class BackgroundTypeChatTheme(BaseModel):
    type: Literal["chat_theme"] = "chat_theme"
    theme_name: str


BackgroundType = (
    BackgroundTypeFill
    | BackgroundTypeWallpaper
    | BackgroundTypePattern
    | BackgroundTypeChatTheme
)


class ChatBackground(BaseModel):
    type: BackgroundType


class ChecklistTasksDone(BaseModel):
    checklist_message: "Message | None" = None
    marked_as_done_task_ids: list[int] | None = None
    marked_as_not_done_task_ids: list[int] | None = None


class ChecklistTasksAdded(BaseModel):
    checklist_message: "Message | None" = None
    tasks: list[ChecklistTask]


class Community(BaseModel):
    id: int
    name: str


class CommunityChatAdded(BaseModel):
    community: Community


class CommunityChatJoined(BaseModel):
    community: Community


class CommunityChatRemoved(BaseModel):
    pass


class DirectMessagePriceChanged(BaseModel):
    are_direct_messages_enabled: bool
    direct_message_star_count: int | None = None


class ForumTopicCreated(BaseModel):
    name: str
    icon_color: int
    icon_custom_emoji_id: str | None = None
    is_name_implicit: Literal[True] | None = None


class ForumTopicEdited(BaseModel):
    name: str | None = None
    icon_custom_emoji_id: str | None = None


class ForumTopicClosed(BaseModel):
    pass


class ForumTopicReopened(BaseModel):
    pass


class GeneralForumTopicHidden(BaseModel):
    pass


class GeneralForumTopicUnhidden(BaseModel):
    pass


class GiveawayCreated(BaseModel):
    prize_star_count: int | None = None


class GiveawayCompleted(BaseModel):
    winner_count: int
    unclaimed_prize_count: int | None = None
    giveaway_message: "Message | None" = None
    is_star_giveaway: Literal[True] | None = None


class ManagedBotCreated(BaseModel):
    bot: User


class PaidMessagePriceChanged(BaseModel):
    paid_message_star_count: int


class PaidMessagesWaived(BaseModel):
    pass


class PollOptionAdded(BaseModel):
    poll_message: "MaybeInaccessibleMessage | None" = None
    option_persistent_id: str
    option_text: str
    option_text_entities: list[MessageEntity] | None = None


class PollOptionDeleted(BaseModel):
    poll_message: "MaybeInaccessibleMessage | None" = None
    option_persistent_id: str
    option_text: str
    option_text_entities: list[MessageEntity] | None = None


class SuggestedPostApproved(BaseModel):
    suggested_post_message: "Message | None" = None
    price: SuggestedPostPrice | None = None
    send_date: int


class SuggestedPostApprovalFailed(BaseModel):
    suggested_post_message: "Message | None" = None
    price: SuggestedPostPrice


class SuggestedPostDeclined(BaseModel):
    suggested_post_message: "Message | None" = None
    comment: str | None = None


class StarAmount(BaseModel):
    amount: int
    nanostar_amount: int | None = None


class SuggestedPostPaid(BaseModel):
    suggested_post_message: "Message | None" = None
    currency: Literal["XTR", "TON"]
    amount: int | None = None
    star_amount: StarAmount | None = None


class SuggestedPostRefunded(BaseModel):
    suggested_post_message: "Message | None" = None
    reason: Literal["post_deleted", "payment_refunded"]


class TonWalletTransfer(BaseModel):
    transaction_id: str
    peer_address: str
    amount: str
    comment: str | None = None


class VideoChatScheduled(BaseModel):
    start_date: int


class VideoChatStarted(BaseModel):
    pass


class VideoChatEnded(BaseModel):
    duration: int


class VideoChatParticipantsInvited(BaseModel):
    users: list[User]


class WebAppData(BaseModel):
    data: str
    button_text: str


class CallbackGame(BaseModel):
    pass


class InlineKeyboardButton(BaseModel):
    text: str
    icon_custom_emoji_id: str | None = None
    style: Literal["danger", "success", "primary"] | None = None
    url: str | None = None
    callback_data: str | None = None
    web_app: WebAppInfo | None = None
    login_url: LoginUrl | None = None
    switch_inline_query: str | None = None
    switch_inline_query_current_chat: str | None = None
    switch_inline_query_chosen_chat: SwitchInlineQueryChosenChat | None = None
    copy_text: CopyTextButton | None = None
    callback_game: CallbackGame | None = None
    pay: bool | None = None
    disabled: DisabledButton | None = None


class InlineKeyboardMarkup(BaseModel):
    inline_keyboard: list[list[InlineKeyboardButton]]
    force_reply: bool | None = None


class Message(BaseModel):
    message_id: int
    message_thread_id: int | None = None
    direct_messages_topic: DirectMessagesTopic | None = None
    from_: User | None = Field(None, alias="from")
    sender_chat: Chat | None = None
    sender_boost_count: int | None = None
    sender_business_bot: User | None = None
    sender_tag: str | None = None
    receiver_user: User | None = None
    ephemeral_message_id: int | None = None
    date: int
    guest_query_id: str | None = None
    business_connection_id: str | None = None
    chat: Chat
    forward_origin: MessageOrigin | None = None
    is_topic_message: Literal[True] | None = None
    is_automatic_forward: Literal[True] | None = None
    reply_to_message: "Message | None" = None
    external_reply: ExternalReplyInfo | None = None
    quote: TextQuote | None = None
    reply_to_story: Story | None = None
    reply_to_checklist_task_id: int | None = None
    reply_to_poll_option_id: str | None = None
    via_bot: User | None = None
    guest_bot_caller_user: User | None = None
    guest_bot_caller_chat: Chat | None = None
    edit_date: int | None = None
    has_protected_content: Literal[True] | None = None
    is_from_offline: Literal[True] | None = None
    is_paid_post: Literal[True] | None = None
    media_group_id: str | None = None
    author_signature: str | None = None
    paid_star_count: int | None = None
    text: str | None = None
    entities: list[MessageEntity] | None = None
    link_preview_options: LinkPreviewOptions | None = None
    suggested_post_info: SuggestedPostInfo | None = None
    effect_id: str | None = None
    rich_message: RichMessage | None = None
    animation: Animation | None = None
    audio: Audio | None = None
    document: Document | None = None
    live_photo: LivePhoto | None = None
    paid_media: PaidMediaInfo | None = None
    photo: list[PhotoSize] | None = None
    sticker: Sticker | None = None
    story: Story | None = None
    video: Video | None = None
    video_note: VideoNote | None = None
    voice: Voice | None = None
    widget: Widget | None = None
    caption: str | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: Literal[True] | None = None
    has_media_spoiler: Literal[True] | None = None
    checklist: Checklist | None = None
    contact: Contact | None = None
    dice: Dice | None = None
    game: Game | None = None
    poll: Poll | None = None
    venue: Venue | None = None
    location: Location | None = None
    new_chat_members: list[User] | None = None
    left_chat_member: User | None = None
    chat_owner_left: ChatOwnerLeft | None = None
    chat_owner_changed: ChatOwnerChanged | None = None
    new_chat_title: str | None = None
    new_chat_photo: list[PhotoSize] | None = None
    delete_chat_photo: Literal[True] | None = None
    group_chat_created: Literal[True] | None = None
    supergroup_chat_created: Literal[True] | None = None
    channel_chat_created: Literal[True] | None = None
    message_auto_delete_timer_changed: MessageAutoDeleteTimerChanged | None = None
    migrate_to_chat_id: int | None = None
    migrate_from_chat_id: int | None = None
    pinned_message: "MaybeInaccessibleMessage | None" = None
    invoice: Invoice | None = None
    successful_payment: SuccessfulPayment | None = None
    refunded_payment: RefundedPayment | None = None
    users_shared: UsersShared | None = None
    chat_shared: ChatShared | None = None
    gift: GiftInfo | None = None
    unique_gift: UniqueGiftInfo | None = None
    gift_upgrade_sent: GiftInfo | None = None
    connected_website: str | None = None
    write_access_allowed: WriteAccessAllowed | None = None
    passport_data: PassportData | None = None
    proximity_alert_triggered: ProximityAlertTriggered | None = None
    boost_added: ChatBoostAdded | None = None
    chat_background_set: ChatBackground | None = None
    checklist_tasks_done: ChecklistTasksDone | None = None
    checklist_tasks_added: ChecklistTasksAdded | None = None
    community_chat_added: CommunityChatAdded | None = None
    community_chat_joined: CommunityChatJoined | None = None
    community_chat_removed: CommunityChatRemoved | None = None
    direct_message_price_changed: DirectMessagePriceChanged | None = None
    forum_topic_created: ForumTopicCreated | None = None
    forum_topic_edited: ForumTopicEdited | None = None
    forum_topic_closed: ForumTopicClosed | None = None
    forum_topic_reopened: ForumTopicReopened | None = None
    general_forum_topic_hidden: GeneralForumTopicHidden | None = None
    general_forum_topic_unhidden: GeneralForumTopicUnhidden | None = None
    giveaway_created: GiveawayCreated | None = None
    giveaway: Giveaway | None = None
    giveaway_winners: GiveawayWinners | None = None
    giveaway_completed: GiveawayCompleted | None = None
    managed_bot_created: ManagedBotCreated | None = None
    paid_message_price_changed: PaidMessagePriceChanged | None = None
    paid_messages_waived: PaidMessagesWaived | None = None
    poll_option_added: PollOptionAdded | None = None
    poll_option_deleted: PollOptionDeleted | None = None
    suggested_post_approved: SuggestedPostApproved | None = None
    suggested_post_approval_failed: SuggestedPostApprovalFailed | None = None
    suggested_post_declined: SuggestedPostDeclined | None = None
    suggested_post_paid: SuggestedPostPaid | None = None
    suggested_post_refunded: SuggestedPostRefunded | None = None
    ton_wallet_transfer: TonWalletTransfer | None = None
    video_chat_scheduled: VideoChatScheduled | None = None
    video_chat_started: VideoChatStarted | None = None
    video_chat_ended: VideoChatEnded | None = None
    video_chat_participants_invited: VideoChatParticipantsInvited | None = None
    web_app_data: WebAppData | None = None
    reply_markup: InlineKeyboardMarkup | None = None


MaybeInaccessibleMessage = InaccessibleMessage | Message


class BusinessBotRights(BaseModel):
    can_reply: Literal[True] | None = None
    can_read_messages: Literal[True] | None = None
    can_delete_sent_messages: Literal[True] | None = None
    can_delete_all_messages: Literal[True] | None = None
    can_edit_name: Literal[True] | None = None
    can_edit_bio: Literal[True] | None = None
    can_edit_profile_photo: Literal[True] | None = None
    can_edit_username: Literal[True] | None = None
    can_change_gift_settings: Literal[True] | None = None
    can_view_gifts_and_stars: Literal[True] | None = None
    can_convert_gifts_to_stars: Literal[True] | None = None
    can_transfer_and_upgrade_gifts: Literal[True] | None = None
    can_transfer_stars: Literal[True] | None = None
    can_manage_stories: Literal[True] | None = None


class BusinessConnection(BaseModel):
    id: str
    user: User
    user_chat_id: int
    date: int
    rights: BusinessBotRights | None = None
    is_enabled: bool


class BusinessMessagesDeleted(BaseModel):
    business_connection_id: str
    chat: Chat
    message_ids: list[int]


class ReactionTypeEmoji(BaseModel):
    type: Literal["emoji"] = "emoji"
    emoji: str


class ReactionTypeCustomEmoji(BaseModel):
    type: Literal["custom_emoji"] = "custom_emoji"
    custom_emoji_id: str


class ReactionTypePaid(BaseModel):
    type: Literal["paid"] = "paid"


ReactionType = ReactionTypeEmoji | ReactionTypeCustomEmoji | ReactionTypePaid


class MessageReactionUpdated(BaseModel):
    chat: Chat
    message_id: int
    user: User | None = None
    actor_chat: Chat | None = None
    date: int
    old_reaction: list[ReactionType]
    new_reaction: list[ReactionType]


class ReactionCount(BaseModel):
    type: ReactionType
    total_count: int


class MessageReactionCountUpdated(BaseModel):
    chat: Chat
    message_id: int
    date: int
    reactions: list[ReactionCount]


class InlineQuery(BaseModel):
    id: str
    from_: User = Field(alias="from")
    query: str
    offset: str
    chat_type: Literal["sender", "private", "group", "supergroup", "channel"] | None = (
        None
    )
    location: Location | None = None


class ChosenInlineResult(BaseModel):
    result_id: str
    from_: User = Field(alias="from")
    location: Location | None = None
    inline_message_id: str | None = None
    query: str


class CallbackQuery(BaseModel):
    id: str
    from_: User = Field(alias="from")
    message: MaybeInaccessibleMessage | None = None
    inline_message_id: str | None = None
    chat_instance: str
    data: str | None = None
    game_short_name: str | None = None


class AreaPosition(BaseModel):
    x_percentage: float
    y_percentage: float
    width_percentage: float
    height_percentage: float
    rotation_angle: float
    corner_radius_percentage: float


class TonNftAttribute(BaseModel):
    trait_type: str
    value: str


class TonNft(BaseModel):
    address: str
    collection_address: str | None = None
    index: str
    name: str
    description: str
    attributes: list[TonNftAttribute] | None = None
    gift: UniqueGift | None = None


class TonWalletCardSticker(BaseModel):
    position: AreaPosition
    nft: TonNft


class TonWalletCard(BaseModel):
    address: str
    amount: str
    stickers: list[TonWalletCardSticker]
    background_nft_address: str | None = None


class WidgetQueryTypeData(BaseModel):
    type: Literal["data"] = "data"
    wallet_card: TonWalletCard | None = None


class WidgetQueryWallet(BaseModel):
    address: str
    amount: str
    public_key: str | None = None
    state_init: str | None = None


class WidgetQueryTypeSignData(BaseModel):
    type: Literal["sign_data"] = "sign_data"
    wallet: WidgetQueryWallet
    sign_data: str


class WidgetQueryTypeSentTransaction(BaseModel):
    type: Literal["sent_transaction"] = "sent_transaction"
    wallet: WidgetQueryWallet
    msg_hash: str


WidgetQueryType = (
    WidgetQueryTypeData | WidgetQueryTypeSignData | WidgetQueryTypeSentTransaction
)


class WidgetQuery(BaseModel):
    id: str
    from_: User = Field(alias="from")
    chat: Chat | None = None
    message_id: int | None = None
    inline_message_id: str | None = None
    chat_instance: str
    chat_type: Literal["sender", "private", "group", "supergroup", "channel"] | None = (
        None
    )
    type: WidgetQueryType
    data: str
    widget_id: str | None = None


class SharedWidgetQuery(BaseModel):
    id: str
    from_: User = Field(alias="from")
    type: WidgetQueryType
    data: str
    widget_id: str


class ShippingQuery(BaseModel):
    id: str
    from_: User = Field(alias="from")
    invoice_payload: str
    shipping_address: ShippingAddress


class PreCheckoutQuery(BaseModel):
    id: str
    from_: User = Field(alias="from")
    currency: str
    total_amount: int
    invoice_payload: str
    shipping_option_id: str | None = None
    order_info: OrderInfo | None = None


class PaidMediaPurchased(BaseModel):
    from_: User = Field(alias="from")
    paid_media_payload: str


class PollAnswer(BaseModel):
    poll_id: str
    voter_chat: Chat | None = None
    user: User | None = None
    option_ids: list[int]
    option_persistent_ids: list[str]


class ChatMemberOwner(BaseModel):
    status: Literal["creator"] = "creator"
    user: User
    is_anonymous: bool
    custom_title: str | None = None


class ChatMemberAdministrator(BaseModel):
    status: Literal["administrator"] = "administrator"
    user: User
    can_be_edited: bool
    is_anonymous: bool
    can_manage_chat: bool
    can_delete_messages: bool
    can_manage_video_chats: bool
    can_restrict_members: bool
    can_promote_members: bool
    can_change_info: bool
    can_invite_users: bool
    can_post_stories: bool
    can_edit_stories: bool
    can_delete_stories: bool
    can_post_messages: bool | None = None
    can_edit_messages: bool | None = None
    can_pin_messages: bool | None = None
    can_manage_topics: bool | None = None
    can_manage_direct_messages: bool | None = None
    can_manage_tags: bool | None = None
    can_send_welcome_messages: bool
    custom_title: str | None = None


class ChatMemberMember(BaseModel):
    status: Literal["member"] = "member"
    tag: str | None = None
    user: User
    until_date: int | None = None


class ChatMemberRestricted(BaseModel):
    status: Literal["restricted"] = "restricted"
    tag: str | None = None
    user: User
    is_member: bool
    can_send_messages: bool
    can_send_audios: bool
    can_send_documents: bool
    can_send_photos: bool
    can_send_videos: bool
    can_send_video_notes: bool
    can_send_voice_notes: bool
    can_send_polls: bool
    can_send_other_messages: bool
    can_add_web_page_previews: bool
    can_react_to_messages: bool
    can_edit_tag: bool
    can_change_info: bool
    can_invite_users: bool
    can_pin_messages: bool
    can_manage_topics: bool
    until_date: int


class ChatMemberLeft(BaseModel):
    status: Literal["left"] = "left"
    user: User


class ChatMemberBanned(BaseModel):
    status: Literal["kicked"] = "kicked"
    user: User
    until_date: int


ChatMember = (
    ChatMemberOwner
    | ChatMemberAdministrator
    | ChatMemberMember
    | ChatMemberRestricted
    | ChatMemberLeft
    | ChatMemberBanned
)


class ChatInviteLink(BaseModel):
    invite_link: str
    creator: User
    creates_join_request: bool
    is_primary: bool
    is_revoked: bool
    name: str | None = None
    expire_date: int | None = None
    member_limit: int | None = None
    pending_join_request_count: int | None = None
    subscription_period: int | None = None
    subscription_price: int | None = None


class ChatMemberUpdated(BaseModel):
    chat: Chat
    from_: User = Field(alias="from")
    date: int
    old_chat_member: ChatMember
    new_chat_member: ChatMember
    invite_link: ChatInviteLink | None = None
    via_join_request: bool | None = None
    via_chat_folder_invite_link: bool | None = None


class ChatJoinRequest(BaseModel):
    chat: Chat
    from_: User = Field(alias="from")
    user_chat_id: int
    date: int
    bio: str | None = None
    invite_link: ChatInviteLink | None = None
    query_id: str | None = None


class ChatBoostSourcePremium(BaseModel):
    source: Literal["premium"] = "premium"
    user: User


class ChatBoostSourceGiftCode(BaseModel):
    source: Literal["gift_code"] = "gift_code"
    user: User


class ChatBoostSourceGiveaway(BaseModel):
    source: Literal["giveaway"] = "giveaway"
    giveaway_message_id: int
    user: User | None = None
    prize_star_count: int | None = None
    is_unclaimed: Literal[True] | None = None


ChatBoostSource = (
    ChatBoostSourcePremium | ChatBoostSourceGiftCode | ChatBoostSourceGiveaway
)


class ChatBoost(BaseModel):
    boost_id: str
    add_date: int
    expiration_date: int
    source: ChatBoostSource


class ChatBoostUpdated(BaseModel):
    chat: Chat
    boost: ChatBoost


class ChatBoostRemoved(BaseModel):
    chat: Chat
    boost_id: str
    remove_date: int
    source: ChatBoostSource


class ManagedBotUpdated(BaseModel):
    user: User
    bot: User


class BotSubscriptionUpdated(BaseModel):
    user: User
    invoice_payload: str
    state: Literal["canceled", "active", "failed"]


class MessageGenerationStopped(BaseModel):
    chat: Chat
    message_thread_id: int | None = None
    draft_id: int


class Update(BaseModel):
    update_id: int
    message: Message | None = None
    edited_message: Message | None = None
    channel_post: Message | None = None
    edited_channel_post: Message | None = None
    business_connection: BusinessConnection | None = None
    business_message: Message | None = None
    edited_business_message: Message | None = None
    deleted_business_messages: BusinessMessagesDeleted | None = None
    guest_message: Message | None = None
    message_reaction: MessageReactionUpdated | None = None
    message_reaction_count: MessageReactionCountUpdated | None = None
    inline_query: InlineQuery | None = None
    chosen_inline_result: ChosenInlineResult | None = None
    callback_query: CallbackQuery | None = None
    widget_query: WidgetQuery | None = None
    shared_widget_query: SharedWidgetQuery | None = None
    shipping_query: ShippingQuery | None = None
    pre_checkout_query: PreCheckoutQuery | None = None
    purchased_paid_media: PaidMediaPurchased | None = None
    poll: Poll | None = None
    poll_answer: PollAnswer | None = None
    my_chat_member: ChatMemberUpdated | None = None
    chat_member: ChatMemberUpdated | None = None
    chat_join_request: ChatJoinRequest | None = None
    chat_boost: ChatBoostUpdated | None = None
    removed_chat_boost: ChatBoostRemoved | None = None
    managed_bot: ManagedBotUpdated | None = None
    subscription: BotSubscriptionUpdated | None = None
    stopped_message_generation: MessageGenerationStopped | None = None


class WebhookInfo(BaseModel):
    url: str
    has_custom_certificate: bool
    pending_update_count: int
    ip_address: str | None = None
    last_error_date: int | None = None
    last_error_message: str | None = None
    last_synchronization_error_date: int | None = None
    max_connections: int | None = None
    allowed_updates: list[str] | None = None


class BotFullInfo(BaseModel):
    id: int
    is_bot: Literal[True] = True
    first_name: str
    username: str | None = None
    active_usernames: list[str] | None = None
    can_join_groups: bool
    can_read_all_group_messages: bool
    supports_guest_queries: bool
    supports_inline_queries: bool
    inline_query_placeholder: str | None = None
    needs_inline_query_location: bool
    can_connect_to_business: bool
    has_main_web_app: bool
    has_topics_enabled: bool
    allows_users_to_create_topics: bool
    has_topic_sidebar: bool
    can_manage_bots: bool
    supports_join_request_queries: bool


class ChatPhoto(BaseModel):
    small_file_id: str
    small_file_unique_id: str
    big_file_id: str
    big_file_unique_id: str


class Birthdate(BaseModel):
    day: int
    month: int
    year: int | None = None


class BusinessIntro(BaseModel):
    title: str | None = None
    message: str | None = None
    sticker: Sticker | None = None


class BusinessLocation(BaseModel):
    address: str
    location: Location | None = None


class BusinessOpeningHoursInterval(BaseModel):
    opening_minute: int
    closing_minute: int


class BusinessOpeningHours(BaseModel):
    time_zone_name: str
    opening_hours: list[BusinessOpeningHoursInterval]


class ChatPermissions(BaseModel):
    can_send_messages: bool | None = None
    can_send_audios: bool | None = None
    can_send_documents: bool | None = None
    can_send_photos: bool | None = None
    can_send_videos: bool | None = None
    can_send_video_notes: bool | None = None
    can_send_voice_notes: bool | None = None
    can_send_polls: bool | None = None
    can_send_other_messages: bool | None = None
    can_add_web_page_previews: bool | None = None
    can_react_to_messages: bool | None = None
    can_edit_tag: bool | None = None
    can_change_info: bool | None = None
    can_invite_users: bool | None = None
    can_pin_messages: bool | None = None
    can_manage_topics: bool | None = None


class AcceptedGiftTypes(BaseModel):
    unlimited_gifts: bool
    limited_gifts: bool
    unique_gifts: bool
    premium_subscription: bool
    gifts_from_channels: bool


class ChatLocation(BaseModel):
    location: Location
    address: str


class UserRating(BaseModel):
    level: int
    rating: int
    current_level_rating: int
    next_level_rating: int | None = None


class EmojiTypeEmoji(BaseModel):
    type: Literal["emoji"] = "emoji"
    emoji: str


class EmojiTypeCustomEmoji(BaseModel):
    type: Literal["custom_emoji"] = "custom_emoji"
    custom_emoji_id: str


EmojiType = EmojiTypeEmoji | EmojiTypeCustomEmoji


class ChatShareThemeEmoji(BaseModel):
    type: Literal["emoji"] = "emoji"
    emojis: list[EmojiType]
    background_backdrop_id: int | None = None


class ChatShareThemeUniqueGift(BaseModel):
    type: Literal["unique_gift"] = "unique_gift"
    gift: UniqueGift


ChatShareTheme = ChatShareThemeEmoji | ChatShareThemeUniqueGift


class ChatFullInfo(BaseModel):
    id: int
    type: Literal["private", "group", "supergroup", "channel"]
    title: str | None = None
    username: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    is_forum: Literal[True] | None = None
    is_direct_messages: Literal[True] | None = None
    accent_color_id: int
    max_reaction_count: int
    photo: ChatPhoto | None = None
    active_usernames: list[str] | None = None
    birthdate: Birthdate | None = None
    business_intro: BusinessIntro | None = None
    business_location: BusinessLocation | None = None
    business_opening_hours: BusinessOpeningHours | None = None
    personal_chat: Chat | None = None
    parent_chat: Chat | None = None
    available_reactions: list[ReactionType] | None = None
    background_custom_emoji_id: str | None = None
    profile_accent_color_id: int | None = None
    profile_background_custom_emoji_id: str | None = None
    emoji_status_custom_emoji_id: str | None = None
    emoji_status_expiration_date: int | None = None
    bio: str | None = None
    has_private_forwards: Literal[True] | None = None
    has_restricted_voice_and_video_messages: Literal[True] | None = None
    join_to_send_messages: Literal[True] | None = None
    join_by_request: Literal[True] | None = None
    description: str | None = None
    invite_link: str | None = None
    pinned_message: Message | None = None
    permissions: ChatPermissions | None = None
    accepted_gift_types: AcceptedGiftTypes
    can_send_paid_media: Literal[True] | None = None
    slow_mode_delay: int | None = None
    unrestrict_boost_count: int | None = None
    message_auto_delete_time: int | None = None
    has_aggressive_anti_spam_enabled: Literal[True] | None = None
    has_hidden_members: Literal[True] | None = None
    has_protected_content: Literal[True] | None = None
    has_visible_history: Literal[True] | None = None
    sticker_set_name: str | None = None
    can_set_sticker_set: Literal[True] | None = None
    custom_emoji_sticker_set_name: str | None = None
    linked_chat_id: int | None = None
    location: ChatLocation | None = None
    rating: UserRating | None = None
    first_profile_audio: Audio | None = None
    unique_gift_colors: UniqueGiftColors | None = None
    paid_message_star_count: int | None = None
    guard_bot: User | None = None
    community: Community | None = None
    ton_wallet_card: TonWalletCard | None = None
    share_theme: ChatShareTheme | None = None


class MessageId(BaseModel):
    message_id: int


class ReplyParameters(BaseModel):
    message_id: int | None = None
    chat_id: int | str | None = None
    ephemeral_message_id: int | None = None
    allow_sending_without_reply: bool | None = None
    quote: str | None = None
    quote_parse_mode: ParseMode | None = None
    quote_entities: list[MessageEntity] | None = None
    quote_rich_texts: list[RichText] | None = None
    quote_position: int | None = None
    checklist_task_id: int | None = None
    poll_option_id: str | None = None


class EphemeralMessageParameters(BaseModel):
    receiver_user_id: int | None = None
    callback_query_id: str | None = None
    replace_callback_query_message: bool | None = None


class InputMediaAnimation(BaseModel):
    type: Literal["animation"] = "animation"
    media: str | InputFile
    thumbnail: str | InputFile | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    width: int | None = None
    height: int | None = None
    duration: int | None = None
    has_spoiler: bool | None = None


class InputMediaAudio(BaseModel):
    type: Literal["audio"] = "audio"
    media: str | InputFile
    thumbnail: str | InputFile | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    duration: int | None = None
    performer: str | None = None
    title: str | None = None


class InputMediaDocument(BaseModel):
    type: Literal["document"] = "document"
    media: str | InputFile
    thumbnail: str | InputFile | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    disable_content_type_detection: bool | None = None


class InputMediaLivePhoto(BaseModel):
    type: Literal["live_photo"] = "live_photo"
    media: str | InputFile
    photo: str | InputFile
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    has_spoiler: bool | None = None


class InputMediaLocation(BaseModel):
    type: Literal["location"] = "location"
    latitude: float
    longitude: float
    horizontal_accuracy: float | None = None


class InputMediaPhoto(BaseModel):
    type: Literal["photo"] = "photo"
    media: str | InputFile
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    has_spoiler: bool | None = None


class InputMediaVenue(BaseModel):
    type: Literal["venue"] = "venue"
    latitude: float
    longitude: float
    title: str
    address: str
    foursquare_id: str | None = None
    foursquare_type: str | None = None
    google_place_id: str | None = None
    google_place_type: str | None = None


class InputMediaVideo(BaseModel):
    type: Literal["video"] = "video"
    media: str | InputFile
    thumbnail: str | InputFile | None = None
    cover: str | InputFile | None = None
    start_timestamp: int | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    width: int | None = None
    height: int | None = None
    duration: int | None = None
    supports_streaming: bool | None = None
    has_spoiler: bool | None = None


InputPollMedia = (
    InputMediaAnimation
    | InputMediaAudio
    | InputMediaDocument
    | InputMediaLivePhoto
    | InputMediaLocation
    | InputMediaPhoto
    | InputMediaVenue
    | InputMediaVideo
)


class InputMediaLink(BaseModel):
    type: Literal["link"] = "link"
    url: str


class InputMediaSticker(BaseModel):
    type: Literal["sticker"] = "sticker"
    media: str | InputFile
    emoji: str | None = None


InputPollOptionMedia = (
    InputMediaAnimation
    | InputMediaLink
    | InputMediaLivePhoto
    | InputMediaLocation
    | InputMediaPhoto
    | InputMediaSticker
    | InputMediaVenue
    | InputMediaVideo
)


class InputPollOption(BaseModel):
    text: str
    text_parse_mode: ParseMode | None = None
    text_entities: list[MessageEntity] | None = None
    media: InputPollOptionMedia | None = None


class InputChecklistTask(BaseModel):
    id: int
    text: str
    parse_mode: ParseMode | None = None
    text_entities: list[MessageEntity] | None = None


class InputChecklist(BaseModel):
    title: str
    parse_mode: ParseMode | None = None
    title_entities: list[MessageEntity] | None = None
    tasks: list[InputChecklistTask]
    others_can_add_tasks: bool | None = None
    others_can_mark_tasks_as_done: bool | None = None


class SuggestedPostParameters(BaseModel):
    price: SuggestedPostPrice | None = None
    send_date: int | None = None


class UserProfilePhotos(BaseModel):
    total_count: int
    photos: list[list[PhotoSize]]


class UserProfileAudios(BaseModel):
    total_count: int
    audios: list[Audio]


class KeyboardButtonRequestUsers(BaseModel):
    request_id: int
    user_is_bot: bool | None = None
    user_is_premium: bool | None = None
    max_quantity: int | None = None
    request_name: bool | None = None
    request_username: bool | None = None
    request_photo: bool | None = None


class ChatAdministratorRights(BaseModel):
    is_anonymous: bool
    can_manage_chat: bool
    can_delete_messages: bool
    can_manage_video_chats: bool
    can_restrict_members: bool
    can_promote_members: bool
    can_change_info: bool
    can_invite_users: bool
    can_post_stories: bool
    can_edit_stories: bool
    can_delete_stories: bool
    can_post_messages: bool | None = None
    can_edit_messages: bool | None = None
    can_pin_messages: bool | None = None
    can_manage_topics: bool | None = None
    can_manage_direct_messages: bool | None = None
    can_manage_tags: bool | None = None
    can_send_welcome_messages: bool


class KeyboardButtonRequestChat(BaseModel):
    request_id: int
    chat_is_channel: bool
    chat_is_forum: bool | None = None
    chat_has_username: bool | None = None
    chat_is_created: bool | None = None
    user_administrator_rights: ChatAdministratorRights | None = None
    bot_administrator_rights: ChatAdministratorRights | None = None
    bot_is_member: bool | None = None
    request_title: bool | None = None
    request_username: bool | None = None
    request_photo: bool | None = None


class KeyboardButtonRequestManagedBot(BaseModel):
    request_id: int
    suggested_name: str | None = None
    suggested_username: str | None = None


class KeyboardButtonPollType(BaseModel):
    type: Literal["quiz", "regular"] | None = None


class KeyboardButton(BaseModel):
    text: str
    icon_custom_emoji_id: str | None = None
    style: Literal["danger", "success", "primary"] | None = None
    request_users: KeyboardButtonRequestUsers | None = None
    request_chat: KeyboardButtonRequestChat | None = None
    request_managed_bot: KeyboardButtonRequestManagedBot | None = None
    request_contact: bool | None = None
    request_location: bool | None = None
    request_poll: KeyboardButtonPollType | None = None
    web_app: WebAppInfo | None = None


class ReplyKeyboardMarkup(BaseModel):
    keyboard: list[list[KeyboardButton]]
    is_persistent: bool | None = None
    resize_keyboard: bool | None = None
    one_time_keyboard: bool | None = None
    input_field_placeholder: str | None = None
    selective: bool | None = None
    force_reply: bool | None = None


class ReplyKeyboardRemove(BaseModel):
    remove_keyboard: Literal[True] = True
    selective: bool | None = None


class ForceReply(BaseModel):
    force_reply: Literal[True] = True
    input_field_placeholder: str | None = None
    selective: bool | None = None


class ChatShareThemeBackdrop(BaseModel):
    id: int
    name: str
    colors: UniqueGiftBackdropColors


class ChatShareThemeBackdrops(BaseModel):
    backdrops: list[ChatShareThemeBackdrop]


class LocationAddress(BaseModel):
    country_code: str
    state: str | None = None
    city: str | None = None
    street: str | None = None


class StoryAreaTypeLocation(BaseModel):
    type: Literal["location"] = "location"
    latitude: float
    longitude: float
    address: LocationAddress | None = None


class StoryAreaTypeSuggestedReaction(BaseModel):
    type: Literal["suggested_reaction"] = "suggested_reaction"
    reaction_type: ReactionType
    is_dark: bool | None = None
    is_flipped: bool | None = None


class StoryAreaTypeLink(BaseModel):
    type: Literal["link"] = "link"
    url: str


class StoryAreaTypeWeather(BaseModel):
    type: Literal["weather"] = "weather"
    temperature: float
    emoji: str
    background_color: int


class StoryAreaTypeUniqueGift(BaseModel):
    type: Literal["unique_gift"] = "unique_gift"
    name: str


StoryAreaType = (
    StoryAreaTypeLocation
    | StoryAreaTypeSuggestedReaction
    | StoryAreaTypeLink
    | StoryAreaTypeWeather
    | StoryAreaTypeUniqueGift
)


class StoryArea(BaseModel):
    position: AreaPosition
    type: StoryAreaType


class ForumTopic(BaseModel):
    message_thread_id: int
    name: str
    icon_color: int
    icon_custom_emoji_id: str | None = None
    is_name_implicit: Literal[True] | None = None


class Gifts(BaseModel):
    gifts: list[Gift]


class OwnedGiftRegular(BaseModel):
    type: Literal["regular"] = "regular"
    gift: Gift
    owned_gift_id: str | None = None
    sender_user: User | None = None
    send_date: int
    text: str | None = None
    entities: list[MessageEntity] | None = None
    is_private: Literal[True] | None = None
    is_saved: Literal[True] | None = None
    can_be_upgraded: Literal[True] | None = None
    was_refunded: Literal[True] | None = None
    convert_star_count: int | None = None
    prepaid_upgrade_star_count: int | None = None
    is_upgrade_separate: Literal[True] | None = None
    unique_gift_number: int | None = None


class OwnedGiftUnique(BaseModel):
    type: Literal["unique"] = "unique"
    gift: UniqueGift
    owned_gift_id: str | None = None
    sender_user: User | None = None
    send_date: int
    is_saved: Literal[True] | None = None
    can_be_transferred: Literal[True] | None = None
    transfer_star_count: int | None = None
    next_transfer_date: int | None = None


OwnedGift = OwnedGiftRegular | OwnedGiftUnique


class OwnedGifts(BaseModel):
    total_count: int
    gifts: list[OwnedGift]
    next_offset: str | None = None


class BotAccessSettings(BaseModel):
    is_access_restricted: bool
    added_users: list[User] | None = None


class BotCommand(BaseModel):
    command: str
    description: str
    is_ephemeral: bool | None = None


class BotCommandScopeDefault(BaseModel):
    type: Literal["default"] = "default"


class BotCommandScopeAllPrivateChats(BaseModel):
    type: Literal["all_private_chats"] = "all_private_chats"


class BotCommandScopeAllGroupChats(BaseModel):
    type: Literal["all_group_chats"] = "all_group_chats"


class BotCommandScopeAllChatAdministrators(BaseModel):
    type: Literal["all_chat_administrators"] = "all_chat_administrators"


class BotCommandScopeChat(BaseModel):
    type: Literal["chat"] = "chat"
    chat_id: int | str


class BotCommandScopeChatAdministrators(BaseModel):
    type: Literal["chat_administrators"] = "chat_administrators"
    chat_id: int | str


class BotCommandScopeChatMember(BaseModel):
    type: Literal["chat_member"] = "chat_member"
    chat_id: int | str
    user_id: int


BotCommandScope = (
    BotCommandScopeDefault
    | BotCommandScopeAllPrivateChats
    | BotCommandScopeAllGroupChats
    | BotCommandScopeAllChatAdministrators
    | BotCommandScopeChat
    | BotCommandScopeChatAdministrators
    | BotCommandScopeChatMember
)


class BotName(BaseModel):
    name: str


class BotDescription(BaseModel):
    description: str


class BotShortDescription(BaseModel):
    short_description: str


class MenuButtonCommands(BaseModel):
    type: Literal["commands"] = "commands"


class MenuButtonWebApp(BaseModel):
    type: Literal["web_app"] = "web_app"
    text: str
    web_app: WebAppInfo


class MenuButtonDefault(BaseModel):
    type: Literal["default"] = "default"


MenuButton = MenuButtonCommands | MenuButtonWebApp | MenuButtonDefault


class UserChatBoosts(BaseModel):
    boosts: list[ChatBoost]


class SentWebAppMessage(BaseModel):
    inline_message_id: str | None = None


class SentGuestMessage(BaseModel):
    inline_message_id: str


class PreparedInlineMessage(BaseModel):
    id: str
    expiration_date: int


class PreparedKeyboardButton(BaseModel):
    id: str


class ResponseParameters(BaseModel):
    migrate_to_chat_id: int | None = None
    retry_after: int | None = None


InputMedia = (
    InputMediaAnimation
    | InputMediaAudio
    | InputMediaDocument
    | InputMediaLivePhoto
    | InputMediaPhoto
    | InputMediaVideo
)


class InputMediaVoiceNote(BaseModel):
    type: Literal["voice_note"] = "voice_note"
    media: str | InputFile
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    duration: int | None = None


class InputPaidMediaLivePhoto(BaseModel):
    type: Literal["live_photo"] = "live_photo"
    media: str | InputFile
    photo: str | InputFile


class InputPaidMediaPhoto(BaseModel):
    type: Literal["photo"] = "photo"
    media: str | InputFile


class InputPaidMediaVideo(BaseModel):
    type: Literal["video"] = "video"
    media: str | InputFile
    thumbnail: str | InputFile | None = None
    cover: str | InputFile | None = None
    start_timestamp: int | None = None
    width: int | None = None
    height: int | None = None
    duration: int | None = None
    supports_streaming: bool | None = None


InputPaidMedia = InputPaidMediaLivePhoto | InputPaidMediaPhoto | InputPaidMediaVideo


class InputProfilePhotoStatic(BaseModel):
    type: Literal["static"] = "static"
    photo: str | InputFile


class InputProfilePhotoAnimated(BaseModel):
    type: Literal["animated"] = "animated"
    animation: str | InputFile
    main_frame_timestamp: float | None = None


InputProfilePhoto = InputProfilePhotoStatic | InputProfilePhotoAnimated


class InputStoryContentPhoto(BaseModel):
    type: Literal["photo"] = "photo"
    photo: str | InputFile


class InputStoryContentVideo(BaseModel):
    type: Literal["video"] = "video"
    video: str | InputFile
    duration: float | None = None
    cover_frame_timestamp: float | None = None
    is_animation: bool | None = None


InputStoryContent = InputStoryContentPhoto | InputStoryContentVideo


class StickerSet(BaseModel):
    name: str
    title: str
    sticker_type: Literal["regular", "mask", "custom_emoji"]
    stickers: list[Sticker]
    thumbnail: PhotoSize | None = None


class InputSticker(BaseModel):
    sticker: str | InputFile
    format: Literal["static", "animated", "video"]
    emoji_list: list[str]
    mask_position: MaskPosition | None = None
    keywords: list[str] | None = None


class InputRichBlockParagraph(BaseModel):
    type: Literal["paragraph"] = "paragraph"
    text: RichText


class InputRichBlockSectionHeading(BaseModel):
    type: Literal["heading"] = "heading"
    text: RichText
    size: int


class InputRichBlockPreformatted(BaseModel):
    type: Literal["pre"] = "pre"
    text: RichText
    language: str | None = None


class InputRichBlockFooter(BaseModel):
    type: Literal["footer"] = "footer"
    text: RichText


class InputRichBlockDivider(BaseModel):
    type: Literal["divider"] = "divider"


class InputRichBlockMathematicalExpression(BaseModel):
    type: Literal["mathematical_expression"] = "mathematical_expression"
    expression: str


class InputRichBlockAnchor(BaseModel):
    type: Literal["anchor"] = "anchor"
    name: str


class InputRichBlockListItem(BaseModel):
    blocks: "list[InputRichBlock]"
    has_checkbox: Literal[True] | None = None
    is_checked: Literal[True] | None = None
    value: int | None = None
    type: Literal["a", "A", "i", "I", "1"] | None = None


class InputRichBlockList(BaseModel):
    type: Literal["list"] = "list"
    items: list[InputRichBlockListItem]


class InputRichBlockBlockQuotation(BaseModel):
    type: Literal["blockquote"] = "blockquote"
    blocks: "list[InputRichBlock]"
    credit: RichText | None = None


class InputRichBlockExpandableBlockQuotation(BaseModel):
    type: Literal["expandable_blockquote"] = "expandable_blockquote"
    blocks: "list[InputRichBlock]"
    credit: RichText | None = None


class InputRichBlockPullQuotation(BaseModel):
    type: Literal["pullquote"] = "pullquote"
    text: RichText
    credit: RichText | None = None


class InputRichBlockCollage(BaseModel):
    type: Literal["collage"] = "collage"
    blocks: "list[InputRichBlock]"
    caption: RichBlockCaption | None = None


class InputRichBlockSlideshow(BaseModel):
    type: Literal["slideshow"] = "slideshow"
    blocks: "list[InputRichBlock]"
    caption: RichBlockCaption | None = None


class InputRichBlockTable(BaseModel):
    type: Literal["table"] = "table"
    cells: list[list[RichBlockTableCell]]
    is_bordered: Literal[True] | None = None
    is_striped: Literal[True] | None = None
    is_compact: Literal[True] | None = None
    caption: RichText | None = None


class InputRichBlockDetails(BaseModel):
    type: Literal["details"] = "details"
    summary: RichText
    blocks: "list[InputRichBlock]"
    is_open: Literal[True] | None = None


class InputRichBlockMap(BaseModel):
    type: Literal["map"] = "map"
    location: Location
    zoom: int | None = None
    width: int | None = None
    height: int | None = None
    caption: RichBlockCaption | None = None


class InputRichBlockButtons(BaseModel):
    type: Literal["buttons"] = "buttons"
    buttons: list[RichMessageButton]
    align: Literal["left", "center", "right"] | None = None


class InputRichBlockAnimation(BaseModel):
    type: Literal["animation"] = "animation"
    animation: InputMediaAnimation
    caption: RichBlockCaption | None = None


class InputRichBlockAudio(BaseModel):
    type: Literal["audio"] = "audio"
    audio: InputMediaAudio
    caption: RichBlockCaption | None = None


class InputRichBlockDocument(BaseModel):
    type: Literal["document"] = "document"
    document: InputMediaDocument
    caption: RichBlockCaption | None = None


class InputRichBlockPhoto(BaseModel):
    type: Literal["photo"] = "photo"
    photo: InputMediaPhoto
    caption: RichBlockCaption | None = None


class InputRichBlockVideo(BaseModel):
    type: Literal["video"] = "video"
    video: InputMediaVideo
    caption: RichBlockCaption | None = None


class InputRichBlockVoiceNote(BaseModel):
    type: Literal["voice_note"] = "voice_note"
    voice_note: InputMediaVoiceNote
    caption: RichBlockCaption | None = None


class InputRichBlockThinking(BaseModel):
    type: Literal["thinking"] = "thinking"
    text: RichText


InputRichBlock = Annotated[
    InputRichBlockParagraph
    | InputRichBlockSectionHeading
    | InputRichBlockPreformatted
    | InputRichBlockFooter
    | InputRichBlockDivider
    | InputRichBlockMathematicalExpression
    | InputRichBlockAnchor
    | InputRichBlockList
    | InputRichBlockBlockQuotation
    | InputRichBlockExpandableBlockQuotation
    | InputRichBlockPullQuotation
    | InputRichBlockCollage
    | InputRichBlockSlideshow
    | InputRichBlockTable
    | InputRichBlockDetails
    | InputRichBlockMap
    | InputRichBlockButtons
    | InputRichBlockAnimation
    | InputRichBlockAudio
    | InputRichBlockDocument
    | InputRichBlockPhoto
    | InputRichBlockVideo
    | InputRichBlockVoiceNote
    | InputRichBlockThinking,
    Field(discriminator="type"),
]


class InputRichMessageMedia(BaseModel):
    id: str
    media: (
        InputMediaAnimation
        | InputMediaAudio
        | InputMediaDocument
        | InputMediaPhoto
        | InputMediaVideo
        | InputMediaVoiceNote
    )


class InputRichMessage(BaseModel):
    blocks: list[InputRichBlock] | None = None
    html: str | None = None
    markdown: str | None = None
    media: list[InputRichMessageMedia] | None = None
    is_rtl: bool | None = None
    skip_entity_detection: bool | None = None


class InlineQueryResultsButton(BaseModel):
    text: str
    web_app: WebAppInfo | None = None
    start_parameter: str | None = None


class InputTextMessageContent(BaseModel):
    message_text: str
    parse_mode: ParseMode | None = None
    entities: list[MessageEntity] | None = None
    link_preview_options: LinkPreviewOptions | None = None


class InputRichMessageContent(BaseModel):
    rich_message: InputRichMessage


class InputLocationMessageContent(BaseModel):
    latitude: float
    longitude: float
    horizontal_accuracy: float | None = None
    live_period: int | None = None
    heading: int | None = None
    proximity_alert_radius: int | None = None


class InputVenueMessageContent(BaseModel):
    latitude: float
    longitude: float
    title: str
    address: str
    foursquare_id: str | None = None
    foursquare_type: str | None = None
    google_place_id: str | None = None
    google_place_type: str | None = None


class InputContactMessageContent(BaseModel):
    phone_number: str
    first_name: str
    last_name: str | None = None
    vcard: str | None = None


class LabeledPrice(BaseModel):
    label: str
    amount: int


class InputInvoiceMessageContent(BaseModel):
    title: str
    description: str
    payload: str
    provider_token: str | None = None
    currency: str
    prices: list[LabeledPrice]
    max_tip_amount: int | None = None
    suggested_tip_amounts: list[int] | None = None
    provider_data: str | None = None
    photo_url: str | None = None
    photo_size: int | None = None
    photo_width: int | None = None
    photo_height: int | None = None
    need_name: bool | None = None
    need_phone_number: bool | None = None
    need_email: bool | None = None
    need_shipping_address: bool | None = None
    send_phone_number_to_provider: bool | None = None
    send_email_to_provider: bool | None = None
    is_flexible: bool | None = None


class InputWidgetMessageContent(BaseModel):
    html: str
    width: int | None = None
    height: int | None = None
    public_data: str | None = None
    chat_data: str | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    allow_queries: bool | None = None
    is_shared: bool | None = None


class InputSharedWidgetMessageContent(BaseModel):
    widget_id: str
    chat_data: str | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None


InputMessageContent = (
    InputTextMessageContent
    | InputRichMessageContent
    | InputLocationMessageContent
    | InputVenueMessageContent
    | InputContactMessageContent
    | InputInvoiceMessageContent
    | InputWidgetMessageContent
    | InputSharedWidgetMessageContent
)


class InlineQueryResultCachedAudio(BaseModel):
    type: Literal["audio"] = "audio"
    id: str
    audio_file_id: str
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultCachedDocument(BaseModel):
    type: Literal["document"] = "document"
    id: str
    title: str
    document_file_id: str
    description: str | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultCachedGif(BaseModel):
    type: Literal["gif"] = "gif"
    id: str
    gif_file_id: str
    title: str | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultCachedMpeg4Gif(BaseModel):
    type: Literal["mpeg4_gif"] = "mpeg4_gif"
    id: str
    mpeg4_file_id: str
    title: str | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultCachedPhoto(BaseModel):
    type: Literal["photo"] = "photo"
    id: str
    photo_file_id: str
    title: str | None = None
    description: str | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultCachedSticker(BaseModel):
    type: Literal["sticker"] = "sticker"
    id: str
    sticker_file_id: str
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultCachedVideo(BaseModel):
    type: Literal["video"] = "video"
    id: str
    video_file_id: str
    title: str
    description: str | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultCachedVoice(BaseModel):
    type: Literal["voice"] = "voice"
    id: str
    voice_file_id: str
    title: str
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultArticle(BaseModel):
    type: Literal["article"] = "article"
    id: str
    title: str
    input_message_content: InputMessageContent
    reply_markup: InlineKeyboardMarkup | None = None
    url: str | None = None
    description: str | None = None
    thumbnail_url: str | None = None
    thumbnail_width: int | None = None
    thumbnail_height: int | None = None


class InlineQueryResultAudio(BaseModel):
    type: Literal["audio"] = "audio"
    id: str
    audio_url: str
    title: str
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    performer: str | None = None
    audio_duration: int | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultContact(BaseModel):
    type: Literal["contact"] = "contact"
    id: str
    phone_number: str
    first_name: str
    last_name: str | None = None
    vcard: str | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None
    thumbnail_url: str | None = None
    thumbnail_width: int | None = None
    thumbnail_height: int | None = None


class InlineQueryResultGame(BaseModel):
    type: Literal["game"] = "game"
    id: str
    game_short_name: str
    reply_markup: InlineKeyboardMarkup | None = None


class InlineQueryResultDocument(BaseModel):
    type: Literal["document"] = "document"
    id: str
    title: str
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    document_url: str
    mime_type: Literal["application/pdf", "application/zip"]
    description: str | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None
    thumbnail_url: str | None = None
    thumbnail_width: int | None = None
    thumbnail_height: int | None = None


class InlineQueryResultGif(BaseModel):
    type: Literal["gif"] = "gif"
    id: str
    gif_url: str
    gif_width: int | None = None
    gif_height: int | None = None
    gif_duration: int | None = None
    thumbnail_url: str
    thumbnail_mime_type: Literal["image/jpeg", "image/gif", "video/mp4"] | None = None
    title: str | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultLocation(BaseModel):
    type: Literal["location"] = "location"
    id: str
    latitude: float
    longitude: float
    title: str
    horizontal_accuracy: float | None = None
    live_period: int | None = None
    heading: int | None = None
    proximity_alert_radius: int | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None
    thumbnail_url: str | None = None
    thumbnail_width: int | None = None
    thumbnail_height: int | None = None


class InlineQueryResultMpeg4Gif(BaseModel):
    type: Literal["mpeg4_gif"] = "mpeg4_gif"
    id: str
    mpeg4_url: str
    mpeg4_width: int | None = None
    mpeg4_height: int | None = None
    mpeg4_duration: int | None = None
    thumbnail_url: str
    thumbnail_mime_type: Literal["image/jpeg", "image/gif", "video/mp4"] | None = None
    title: str | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultPhoto(BaseModel):
    type: Literal["photo"] = "photo"
    id: str
    photo_url: str
    thumbnail_url: str
    photo_width: int | None = None
    photo_height: int | None = None
    title: str | None = None
    description: str | None = None
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultVenue(BaseModel):
    type: Literal["venue"] = "venue"
    id: str
    latitude: float
    longitude: float
    title: str
    address: str
    foursquare_id: str | None = None
    foursquare_type: str | None = None
    google_place_id: str | None = None
    google_place_type: str | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None
    thumbnail_url: str | None = None
    thumbnail_width: int | None = None
    thumbnail_height: int | None = None


class InlineQueryResultVideo(BaseModel):
    type: Literal["video"] = "video"
    id: str
    video_url: str
    mime_type: Literal["text/html", "video/mp4"]
    thumbnail_url: str
    title: str
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    show_caption_above_media: bool | None = None
    video_width: int | None = None
    video_height: int | None = None
    video_duration: int | None = None
    description: str | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


class InlineQueryResultVoice(BaseModel):
    type: Literal["voice"] = "voice"
    id: str
    voice_url: str
    title: str
    caption: str | None = None
    parse_mode: ParseMode | None = None
    caption_entities: list[MessageEntity] | None = None
    voice_duration: int | None = None
    reply_markup: InlineKeyboardMarkup | None = None
    input_message_content: InputMessageContent | None = None


InlineQueryResult = (
    InlineQueryResultCachedAudio
    | InlineQueryResultCachedDocument
    | InlineQueryResultCachedGif
    | InlineQueryResultCachedMpeg4Gif
    | InlineQueryResultCachedPhoto
    | InlineQueryResultCachedSticker
    | InlineQueryResultCachedVideo
    | InlineQueryResultCachedVoice
    | InlineQueryResultArticle
    | InlineQueryResultAudio
    | InlineQueryResultContact
    | InlineQueryResultGame
    | InlineQueryResultDocument
    | InlineQueryResultGif
    | InlineQueryResultLocation
    | InlineQueryResultMpeg4Gif
    | InlineQueryResultPhoto
    | InlineQueryResultVenue
    | InlineQueryResultVideo
    | InlineQueryResultVoice
)


class ShippingOption(BaseModel):
    id: str
    title: str
    prices: list[LabeledPrice]


class RevenueWithdrawalStatePending(BaseModel):
    type: Literal["pending"] = "pending"


class RevenueWithdrawalStateSucceeded(BaseModel):
    type: Literal["succeeded"] = "succeeded"
    date: int
    url: str


class RevenueWithdrawalStateFailed(BaseModel):
    type: Literal["failed"] = "failed"


RevenueWithdrawalState = (
    RevenueWithdrawalStatePending
    | RevenueWithdrawalStateSucceeded
    | RevenueWithdrawalStateFailed
)


class AffiliateInfo(BaseModel):
    affiliate_user: User | None = None
    affiliate_chat: Chat | None = None
    commission_per_mille: int
    amount: int
    nanostar_amount: int | None = None


class TransactionPartnerUser(BaseModel):
    type: Literal["user"] = "user"
    transaction_type: Literal[
        "invoice_payment",
        "paid_media_payment",
        "gift_purchase",
        "premium_purchase",
        "business_account_transfer",
    ]
    user: User
    affiliate: AffiliateInfo | None = None
    invoice_payload: str | None = None
    subscription_period: int | None = None
    paid_media: list[PaidMedia] | None = None
    paid_media_payload: str | None = None
    gift: Gift | None = None
    premium_subscription_duration: int | None = None


class TransactionPartnerChat(BaseModel):
    type: Literal["chat"] = "chat"
    chat: Chat
    gift: Gift | None = None


class TransactionPartnerAffiliateProgram(BaseModel):
    type: Literal["affiliate_program"] = "affiliate_program"
    sponsor_user: User | None = None
    commission_per_mille: int


class TransactionPartnerFragment(BaseModel):
    type: Literal["fragment"] = "fragment"
    withdrawal_state: RevenueWithdrawalState | None = None


class TransactionPartnerTelegramAds(BaseModel):
    type: Literal["telegram_ads"] = "telegram_ads"


class TransactionPartnerTelegramApi(BaseModel):
    type: Literal["telegram_api"] = "telegram_api"
    request_count: int


class TransactionPartnerOther(BaseModel):
    type: Literal["other"] = "other"


TransactionPartner = (
    TransactionPartnerUser
    | TransactionPartnerChat
    | TransactionPartnerAffiliateProgram
    | TransactionPartnerFragment
    | TransactionPartnerTelegramAds
    | TransactionPartnerTelegramApi
    | TransactionPartnerOther
)


class StarTransaction(BaseModel):
    id: str
    amount: int
    nanostar_amount: int | None = None
    date: int
    source: TransactionPartner | None = None
    receiver: TransactionPartner | None = None


class StarTransactions(BaseModel):
    transactions: list[StarTransaction]


class PassportElementErrorDataField(BaseModel):
    source: Literal["data"] = "data"
    type: Literal[
        "personal_details",
        "passport",
        "driver_license",
        "identity_card",
        "internal_passport",
        "address",
    ]
    field_name: str
    data_hash: str
    message: str


class PassportElementErrorFrontSide(BaseModel):
    source: Literal["front_side"] = "front_side"
    type: Literal["passport", "driver_license", "identity_card", "internal_passport"]
    file_hash: str
    message: str


class PassportElementErrorReverseSide(BaseModel):
    source: Literal["reverse_side"] = "reverse_side"
    type: Literal["driver_license", "identity_card"]
    file_hash: str
    message: str


class PassportElementErrorSelfie(BaseModel):
    source: Literal["selfie"] = "selfie"
    type: Literal["passport", "driver_license", "identity_card", "internal_passport"]
    file_hash: str
    message: str


class PassportElementErrorFile(BaseModel):
    source: Literal["file"] = "file"
    type: Literal[
        "utility_bill",
        "bank_statement",
        "rental_agreement",
        "passport_registration",
        "temporary_registration",
    ]
    file_hash: str
    message: str


class PassportElementErrorFiles(BaseModel):
    source: Literal["files"] = "files"
    type: Literal[
        "utility_bill",
        "bank_statement",
        "rental_agreement",
        "passport_registration",
        "temporary_registration",
    ]
    file_hashes: list[str]
    message: str


class PassportElementErrorTranslationFile(BaseModel):
    source: Literal["translation_file"] = "translation_file"
    type: Literal[
        "passport",
        "driver_license",
        "identity_card",
        "internal_passport",
        "utility_bill",
        "bank_statement",
        "rental_agreement",
        "passport_registration",
        "temporary_registration",
    ]
    file_hash: str
    message: str


class PassportElementErrorTranslationFiles(BaseModel):
    source: Literal["translation_files"] = "translation_files"
    type: Literal[
        "passport",
        "driver_license",
        "identity_card",
        "internal_passport",
        "utility_bill",
        "bank_statement",
        "rental_agreement",
        "passport_registration",
        "temporary_registration",
    ]
    file_hashes: list[str]
    message: str


class PassportElementErrorUnspecified(BaseModel):
    source: Literal["unspecified"] = "unspecified"
    type: str
    element_hash: str
    message: str


PassportElementError = (
    PassportElementErrorDataField
    | PassportElementErrorFrontSide
    | PassportElementErrorReverseSide
    | PassportElementErrorSelfie
    | PassportElementErrorFile
    | PassportElementErrorFiles
    | PassportElementErrorTranslationFile
    | PassportElementErrorTranslationFiles
    | PassportElementErrorUnspecified
)


class GameHighScore(BaseModel):
    position: int
    user: User
    score: int


# 在事件模块继承 Message 前解析递归引用。
Message.model_rebuild()
