PRAGMA foreign_keys=ON;
--Accessibility database schema

--1.Accessibility profiles
create table if not exists AccessibilityProfiles(
    profile_id integer primary key autoincrement,
    profile_name text not null unique,
    avoid_stairs integer not null default 0 check (avoid_stairs in (0,1)),
    prefer_ramps integer not null default 0 check (prefer_ramps in (0,1)),
    avoid_uneven_surface integer not null default 0 check (avoid_uneven_surface in(0,1)),
    avoid_steep_paths integer not null default 0 check (avoid_steep_paths in (0,1))
);

--2.Users
create table if not exists Users(
    user_id integer primary key autoincrement,
    name text not null,
    email text not null unique,
    profile_id integer,
    created_at text not null default current_timestamp,
    foreign key(profile_id) references AccessibilityProfiles(profile_id)  on delete set NULL
);

--3.Locations
create table if not exists Locations(
    location_id integer primary key autoincrement,
    name text not null,
    latitude real not null check(latitude>=-90 and latitude<=90),
    longitude real not null check(longitude>=-180 and longitude<=180),
    location_type text
);

--4.accessibility features
create table if not exists AccessibilityFeatures(
    feature_id integer primary key autoincrement,
    location_id integer not null,
    feature_type text not null,
    status text not null default 'available'
    check(
            status in(
                'available',
                'unavailable',
                'unknown'
            )
 ),
    description text,
     foreign key(location_id) references Locations(location_id) on delete cascade
);

--5.Community Reports 
create table if not exists CommunityReports(
    report_id integer primary key autoincrement,
    user_id integer,
    location_id integer not null,
    report_type text not null,
    description text not null,
    status text not null default 'pending'
    check(
            status in(
                'pending',
                'verified',
                'active',
                'inactive'
            )
 ),
    confidence real default 0.5
        check(
            confidence>=0 and confidence <=1
        ),
    created_at text not null default current_timestamp,
    expires_at text,
    foreign key(user_id) references Users(user_id) on delete set NULL,
    foreign key(location_id) references Locations(location_id) on delete cascade
);

--6.Routes
create table if not exists Routes(
    route_id integer primary key autoincrement,
    source_location_id integer not null,
    destination_location_id integer not null,
    distance_km real not null check(distance_km >=0),
    duration_minutes real
        check(
            duration_minutes is NULL
            or duration_minutes >0
        ),
    accessibility_cost real
        check(
            accessibility_cost IS NULL
            or accessibility_cost >=0
        ),
    total_cost real
        check(
            total_cost is NULL or total_cost >=0
        ),
    created_at text not null default current_timestamp,
    foreign key(source_location_id) references Locations(location_id),
    foreign key(destination_location_id) references Locations(location_id)
);


-- 7. Route Segments
-- Stores connections between two locations

CREATE TABLE IF NOT EXISTS RouteSegments (
    segment_id INTEGER PRIMARY KEY AUTOINCREMENT,

    start_location_id INTEGER NOT NULL,
    end_location_id INTEGER NOT NULL,

    distance REAL NOT NULL CHECK(distance > 0),

    stairs INTEGER NOT NULL DEFAULT 0
        CHECK(stairs IN (0, 1)),

    ramp INTEGER NOT NULL DEFAULT 0
        CHECK(ramp IN (0, 1)),

    uneven_surface INTEGER NOT NULL DEFAULT 0
        CHECK(uneven_surface IN (0, 1)),

    steep INTEGER NOT NULL DEFAULT 0
        CHECK(steep IN (0, 1)),

    blocked INTEGER NOT NULL DEFAULT 0
        CHECK(blocked IN (0, 1)),

    FOREIGN KEY(start_location_id)
        REFERENCES Locations(location_id),

    FOREIGN KEY(end_location_id)
        REFERENCES Locations(location_id),

    CHECK(start_location_id != end_location_id)
);

CREATE INDEX IF NOT EXISTS idx_segments_start
ON RouteSegments(start_location_id);

CREATE INDEX IF NOT EXISTS idx_segments_end
ON RouteSegments(end_location_id);




--Indexes
create index if not exists idx_users_profile on Users(profile_id);
create index if not exists idx_features_location on AccessibilityFeatures(location_id);
create index if not exists idx_reports_location on CommunityReports(location_id);
create index if not exists idx_reports_status on CommunityReports(status);
create index if not exists idx_routes_source on Routes(source_location_id);
create index if not exists idx_routes_destination on Routes(destination_location_id);