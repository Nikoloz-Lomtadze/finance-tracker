create table categories(   --- table which collects possible categories on which you can spend money
	category_id int generated always as identity primary key,
	category_name varchar(25) not null,
	category_type varchar(20) not null 
		check(category_type in ('expense','income')) not null,
	description varchar(100) null
);



create table users(  --- table with users information
	user_id  int generated always as identity primary key,
	username varchar(20) unique not null,
	email varchar(50) unique not null,
	created_at timestamp default current_timestamp,
	
	CONSTRAINT chk_email_domain -- check if email is writed correct way
		check(
			email like '%@gmail.com' or
			email like '%@mail.ru' or
			email like '%@yahoo.com'
		)
);



create table transactions( -- main table which collects info about transactions
transaction_id int generated always as identity primary key,
user_id int not null,
category_id int not null,
amount numeric(10,2) not null,
transaction_type varchar(20) 
	check(transaction_type in ('expense','income')) not null,
transaction_date timestamp default current_timestamp,
description varchar(100) null,
changed_at timestamp default current_timestamp,

foreign key(user_id) references users(user_id),
foreign key(category_id) references categories(category_id)
);
------------------------------- inserts
insert into users(username,email)
values
('john.doe1','john.doe.1@gmail.com'),
('janet.doe2','janet.doe22@yahoo.com');
--('nikogamer772','niko.gaming.73@abc') check if constraint works

insert into categories(category_name,category_type,description)
values
('income','income','income money from job'),
('transport','expense','money spent on transport'),
('food','expense','money spent on food'),
('health','expense','money spent on Health'),
('education','expense','money spent on education'),
('entertainment','expense','money spent on fun');


insert into transactions(user_id,category_id,amount,transaction_type)
values
(1,1,150,'expense'),
(1,4,44,'expense');
-------------------------------

--- function that checks if transaction_type is same in category_type
create function check_transaction_type() returns trigger as $$
DECLARE
    cat_type varchar;
BEGIN
    select category_type into cat_type from categories
    where category_id = new.category_id;

    if NEW.transaction_type <> cat_type then
        raise exception 'transaction type must match category type!!';
    end if;

    return new;
END;
$$ language plpgsql;

---------------------------------------------------------------------

--- function which changes last changed date on item in table
create or replace  function change_changed_at() returns trigger as $$
begin
	new.changed_at := current_timestamp;
	return new;
end;
$$language plpgsql;
----------------------------------------------------------------------

create trigger chk_type --- trigger to check check_transaction_type on every row
before update or insert on transactions
for each row
execute function check_transaction_type();

create trigger chng_change --- trigger to change changed_at on update row
before update on transactions
for each row
execute function change_changed_at();

---------------------------------- indexes
CREATE INDEX idx_transactions_user ON transactions(user_id);
CREATE INDEX idx_transactions_category ON transactions(category_id);
CREATE INDEX idx_transactions_date ON transactions(transaction_date);
CREATE INDEX idx_transactions_user_type ON transactions(user_id, transaction_type);


