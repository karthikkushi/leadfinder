-- Backup runs ask "did today's email already go out?" (worker_sent_today). Without an index that count reads every
-- Indian lead (about 60,000 pages) and can pass the 3-second limit; the run then assumes "no" and mails again.
create index if not exists leads_emailed_idx on public.leads (country, emailed_at) where emailed_at is not null;
