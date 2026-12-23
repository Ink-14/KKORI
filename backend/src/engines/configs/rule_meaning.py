from src.engines.configs.rule_builder import RuleBuilder, AND, OR, NOT, tag, tags, tag_form, form, forms, lemma, batchim, longer, SpacingRule, KoSpellRules
from src.models.interface import Tag, TagGroup, SpellErrorType

def rule() -> RuleBuilder:
    return RuleBuilder(SpellErrorType.MEANING)

_MEANING_DUPLICATED: list[KoSpellRules] = [
    *rule().id("MEANING_미리_예")
    .tag_form(Tag.일반부사, "미리")
    .AND(tag(Tag.일반명사), forms({"예견", "예방", "예언", "예습", "예고", "예측", "예약", "예단", "예매"}))
    .msg("'미리'에 이미 '예(豫)'의 의미가 포함되어 있습니다.").build(),

    *rule().id("MEANING_부상_입다")
    .tag_form(Tag.일반명사, "부상").context()
    .any().opt().context()
    .any().opt().context()
    .tag_form(Tag.동사불규칙활용, "입")
    .msg("'부상'에 '입다'의 뜻이 포함되어 있습니다. '부상당하다' 등으로 쓸 것을 권장합니다.").build(),
    
    *rule().id("MEANING_OO_소리")
    .AND(tag(Tag.일반명사), forms({"비명", "신음", "함성"}))
    .tag_form(Tag.일반명사, "소리")
    .msg("'비명/신음/함성'에 이미 '소리'의 의미가 포함되어 있습니다. '소리'를 삭제하는 것을 권장합니다.").build(),

        *rule().id("MEAING_다시_SUP").sup(2)
        .tag_form(Tag.관형사, "두").context()
        .tag_form(Tag.의존명사, "번").context()
        .tag_form(Tag.일반부사, "다시")
        .forms({"되돌이키", "되돌리", "회복", "재", "재건", "재회", "재개", "재탕", "재발", "재고"}).context().build(),
    
    *rule().id("MEANING_다시_되")
    .tag_form(Tag.일반부사, "다시")
    .AND(tag(Tag.동사), forms({"되돌이키", "되돌리"}))
    .msg("'다시'에 이미 '되-'의 의미가 포함되어 있습니다.").build(),

    *rule().id("MEANING_다시_회복")
    .tag_form(Tag.일반부사, "다시")
    .AND(tag(Tag.일반명사), forms({"회복"}))
    .msg("'회복(回復)'에 이미 '다시'의 의미가 포함되어 있습니다.").build(),
    
    *rule().id("MEANING_다시_재_명사")
    .tag_form(Tag.일반부사, "다시")
    .AND(tag(Tag.일반명사), forms({"재건", "재회", "재개", "재탕", "재발", "재고"}))
    .msg("'{form[1]}'의 '재(再)'에 이미 '다시'의 의미가 포함되어 있습니다.").build(),

    *rule().id("MEANING_다시_재_체언접두사")
    .tag_form(Tag.일반부사, "다시")
    .tag_form(Tag.체언접두사, "재")
    .NOT(form("방송")).context()
    .msg("'다시'에 이미 '재(再)'의 의미가 포함되어 있습니다.").build(),
    
    *rule().id("MEANING_전_앞")
    .AND(tag(Tag.일반명사), forms({"역전", "영전"}))
    .tag_form(Tag.일반명사, "앞")
    .msg("'전(前)'에 이미 '앞'의 의미가 포함되어 있습니다.").build(),

    *rule().id("MEANING_이견")
    .tag_form(Tag.관형사, "다른")
    .tag_form(Tag.일반명사, "이견")
    .msg("'이견(異見)'에 이미 '다른'의 의미가 포함되어 있습니다. '다른 의견' 혹은 '이견'으로만 쓸 것을 권장합니다.").build(),

    *rule().id("MEANING_매OO마다")
    .tag_form(Tag.관형사, "매").context()
    .any().context()
    .tag_form(Tag.보조사, "마다")
    .msg("'매(每)'에 이미 '마다'의 의미가 포함되어 있습니다.").build(),

    *rule().id("MEANING_매화마다")
    .tag_form(Tag.일반명사, "매화")
    .tag_form(Tag.보조사, "마다")
    .msg("'화마다'의 의미라면, '매 화'로 띄어 써야 합니다. 또한 '매(每)'에 이미 '마다'의 의미가 포함되어 있습니다.").build(),

    *rule().id("MEANING_매일매일마다")
    .tag_form(Tag.일반명사, "매일매일")
    .tag_form(Tag.보조사, "마다")
    .msg("'매(每)'에 이미 '마다'의 의미가 포함되어 있습니다.").build(),

    *rule().id("MEANING_매년마다")  
    .tag_form(Tag.일반부사, "매년")
    .tag_form(Tag.보조사, "마다")
    .msg("'매(每)'에 이미 '마다'의 의미가 포함되어 있습니다.").build(),
    
    *rule().id("MEANING_당일 날")
    .tag_form(Tag.일반명사, "당일")
    .tag_form(Tag.일반명사, "날")
    .msg("'당일'에 이미 '날'의 의미가 포함되어 있습니다.").build(),

    *rule().id("MEANING_백주 대낮")
    .tag_form(Tag.일반명사, "백주")
    .tag_form(Tag.일반명사, "대낮")
    .msg("'백주(白晝)'와 '대낮'은 동의어입니다.").build(),

    *rule().id("MEANING_위에 상술")
    .AND(tag(Tag.일반명사), forms({"위", "앞"}))
    .AND(tag(Tag.부사격조사), forms({"에", "에서"}))
    .tag_form(Tag.일반명사, "상술")
    .tag_form(Tag.동사파생접미사, "하").context()
    .msg("'상술'에 이미 '{form[0]}'의 의미가 포함되어 있습니다.").build(),

    *rule().id("MEANING_뒤에 후술/하술")
    .AND(tag(Tag.일반명사), forms({"뒤", "나중"}))
    .AND(tag(Tag.부사격조사), forms({"에", "에서"}))
    .AND(tag(Tag.일반명사), forms({"후술", "하술"}))
    .AND(tags({Tag.동사, Tag.동사파생접미사}), form("하")).context()
    .msg("'{form[2]}'에 이미 '{form[0]}'의 의미가 포함되어 있습니다.").build(),
]

_GRAMMAR_DUPLICATED = [
    *rule().id("MEANING_잊히다")
    .tag_form(Tag.동사, "잊히")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'잊혀지다'는 이중 피동 표현이므로 'merge((\"잊히\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),

    *rule().id("MEANING_잊히다_2")
    .tag_form(Tag.동사, "잊혀지")
    .any()
    .msg("'잊혀지다'는 이중 피동 표현이므로 'merge((\"잊히\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),

    *rule().id("MEANING_갇히다")
    .tag_form(Tag.동사, "갇히")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'갇혀지다'는 이중 피동 표현이므로 'merge((\"갇히\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),
    
    *rule().id("MEANING_불리다")
    .tag_form(Tag.동사, "불리우")
    .any()
    .msg("'불리우다'는 이중 피동 표현이므로 'merge((\"불리\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),
    
    *rule().id("MEANING_쓰이다")
    .tag_form(Tag.동사, "쓰이")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'쓰여지다'는 이중 피동 표현이므로 'merge((\"쓰이\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),
    
    *rule().id("MEANING_적히다")
    .tag_form(Tag.동사, "적히")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'적혀지다'는 이중 피동 표현이므로 'merge((\"적히\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),
    
    *rule().id("MEANING_믿기다")
    .tag_form(Tag.동사, "믿기")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'믿겨지다'는 이중 피동 표현이므로 'merge((\"믿\", \"동사\"), (\"어\", \"연결어미\"), (\"지\", \"연결어미\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),
    
    *rule().id("MEANING_짜이다")
    .tag_form(Tag.동사, "짜이")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'짜여지다'는 이중 피동 표현이므로 'merge((\"짜이\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),
    
    *rule().id("MEANING_설레다")
    .tag_form(Tag.동사, "설레이")
    .any()
    .msg("'설레이다'는 이중 피동 표현이므로 'merge((\"설레\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),
    
    *rule().id("MEANING_덮이다")
    .tag_form(Tag.동사, "덮이")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'덮여지다'는 이중 피동 표현이므로 'merge((\"덮이\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),
    
    *rule().id("MEANING_씌다")
    .tag_form(Tag.동사, "씌이")
    .any()
    .msg("'씌이다'는 이중 피동 표현이므로 'merge((\"씌\", \"동사\"), ({dform[1]}, {dtag[1]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),
    
    *rule().id("MEANING_담기다")
    .tag_form(Tag.동사, "담기")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'담겨지다'는 이중 피동 표현이므로 'merge((\"담기\", \"동사\"), ({dform[3]}, {dtag[3]}))' 또는 '담아merge((\"지\", \"연결어미\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),

    *rule().id("MEANING_처하다")
    .tag_form(Tag.동사, "처하")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'처해지다'는 이중 피동 표현이므로 'merge((\"처하\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),

    *rule().id("MEANING_깃들어지다")
    .tag_form(Tag.동사, "깃들")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'깃들어지다'는 이중 피동 표현이므로 'merge((\"깃들\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),

    *rule().id("MEANING_깔려지다")
    .tag_form(Tag.동사, "깔리")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'깔리어지다'는 이중 피동 표현이므로 'merge((\"깔리\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),

    *rule().id("MEANING_치우쳐지다")
    .tag_form(Tag.동사, "치우치")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'치우쳐지다'는 이중 피동 표현이므로 'merge((\"치우치\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),
    
    *rule().id("MEANING_옥죄어지다")
    .tag_form(Tag.동사, "옥죄")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'옥죄어지다'는 이중 피동 표현이므로 'merge((\"옥죄이\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),

    *rule().id("MEANING_놓여지다")
    .tag_form(Tag.동사, "놓이")
    .tag_form(Tag.연결어미, "어")
    .tag_form(Tag.보조용언, "지")
    .any()
    .msg("'놓여지다'는 이중 피동 표현이므로 'merge((\"놓이\", \"동사\"), ({dform[3]}, {dtag[3]}))'batchim(\"으로\", \"로\") 쓸 것을 권장합니다.").build(),
]

MEANING_ERRORS = [
    *_MEANING_DUPLICATED,
    *_GRAMMAR_DUPLICATED,
]