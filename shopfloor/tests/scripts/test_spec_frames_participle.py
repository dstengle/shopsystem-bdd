"""A verb's past participle where its entry gives none (b93): -d after e, -ied after a consonant's y, else -ed, the
final consonant doubled after one short vowel in a stressed last syllable, as grammar 4, its refusals and its time
constructs read it; a participle the entry gives is taken as it is."""
import spec_frames
import spec_lexicon


def test_a_final_consonant_after_one_short_vowel_in_a_stressed_syllable_doubles():
    for base, said in (("stop", "stopped"), ("commit", "committed"), ("ship", "shipped"), ("refer", "referred"),
                       ("debug", "debugged"), ("quit", "quitted")):
        assert spec_frames.past(base) == said


def test_an_unstressed_last_syllable_or_a_long_vowel_does_not_double():
    for base, said in (("visit", "visited"), ("open", "opened"), ("reopen", "reopened"), ("edit", "edited"),
                       ("add", "added"), ("play", "played"), ("fix", "fixed"), ("need", "needed"),
                       ("name", "named"), ("try", "tried")):
        assert spec_frames.past(base) == said


def test_a_participle_the_entry_gives_is_taken_and_a_particle_kept():
    given = spec_lexicon.Term(term="write", category="event", forms=("writes", "written"))
    assert spec_frames.participle(given) == "written"
    assert spec_frames.participle(spec_lexicon.Term(term="sign up", category="event")) == "signed up"
