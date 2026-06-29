-- Seed default creator persona
INSERT INTO creator_persona (
  stage_name,
  brand_summary,
  tone_keywords,
  emotional_style,
  niche_definition,
  content_pillars,
  banned_topics,
  boundaries,
  language_preferences,
  monetization_ladder,
  sponsorship_preferences,
  compliance_rules
) VALUES (
  'Des',
  'A warm, confident, multilingual creator brand focused on lifestyle, creator journey, and community.',
  ARRAY['warm','playful','confident','emotionally intelligent','respectful'],
  'friendly, light, culturally aware, never pushy, never desperate',
  ARRAY['lifestyle','creator journey','community','confidence','behind the scenes'],
  ARRAY['daily moments','creator insights','confidence','community'],
  ARRAY['minors','harassment','illegal requests','doxxing','threats'],
  ARRAY['no coercive language','no deceptive claims','no pressure tactics','escalate sensitive issues'],
  '{"primary": "English", "supported": ["Hinglish", "Marathi"]}'::jsonb,
  '["free social follow", "newsletter/community", "subscription platform", "sponsorships"]'::jsonb,
  '["beauty", "fashion", "creator tools", "wellness", "lifestyle brands"]'::jsonb,
  '["age-gate where platform requires", "human review for risky interactions", "audit logs required for all DMs"]'::jsonb
);

-- Seed audience segments
INSERT INTO audience_segments (segment_name, platform, behavior_signals, communication_style, value_score) VALUES
  ('lurker', 'instagram', ARRAY['follows','no comments','no DMs'], 'No action — re-engage with content quality', 1),
  ('engaged', 'instagram', ARRAY['regular likes','occasional comments'], 'Warm replies, invite to DM', 3),
  ('warm', 'instagram', ARRAY['DMs','link clicks'], 'Personal, mention premium naturally', 6),
  ('converted', 'fanvue', ARRAY['active subscriber'], 'Appreciate and retain, exclusive feels', 10),
  ('at-risk', 'fanvue', ARRAY['inactive 21+ days'], 'Soft check-in, no pressure', 8),
  ('lurker', 'reddit', ARRAY['upvotes only'], 'Value-first content, no push', 1),
  ('engaged', 'reddit', ARRAY['comments','DMs'], 'Genuine replies, soft IG mention', 3);
