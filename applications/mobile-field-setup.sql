-- スマホ現場型の試作アプリ（applications/mobile-field/）が読む表と、見本のデータ。
-- アプリを取り込むワークスペースの parsing schema で、取り込む前に1回流す。
-- 地名と作業はすべて架空の見本。

create table field_jobs (
    job_id      number         primary key,
    start_time  varchar2(5)    not null,
    place       varchar2(100)  not null,
    work        varchar2(200)  not null,
    status      varchar2(10)   default 'todo' not null
                               check (status in ('todo', 'doing', 'done', 'revisit')),
    result_note varchar2(500),
    saved       varchar2(1)    default 'N' not null
                               check (saved in ('Y', 'N'))
);

insert into field_jobs (job_id, start_time, place, work, status) values (1, '08:30', '北町３丁目 集合住宅', '給水ポンプ 定期点検', 'done');
insert into field_jobs (job_id, start_time, place, work, status) values (2, '09:00', '川べり公民館', '空調フィルター交換', 'done');
insert into field_jobs (job_id, start_time, place, work, status) values (3, '10:30', '南台２丁目 戸建て', '給湯器 異音の確認', 'doing');
insert into field_jobs (job_id, start_time, place, work, status) values (4, '13:00', '中央通り 店舗ビル３階', '換気扇 交換', 'todo');
insert into field_jobs (job_id, start_time, place, work, status) values (5, '14:30', '東坂 倉庫', '消火設備 点検（前回 要再訪）', 'revisit');
insert into field_jobs (job_id, start_time, place, work, status) values (6, '16:00', '西の森 保育施設', '排水管 清掃', 'todo');
commit;
