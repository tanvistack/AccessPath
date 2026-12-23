--Accesspath sample data

--accessibilty profiles

insert into AccessibilityProfiles(profile_name,avoid_stairs,prefer_ramps,avoid_uneven_surface,avoid_steep_paths) values('wheelchair-Friendly',1,1,1,1);
insert into AccessibilityProfiles(profile_name,avoid_stairs,prefer_ramps,avoid_uneven_surface,avoid_steep_paths) values('Temporary injury',1,1,0,1);
insert into AccessibilityProfiles(profile_name,avoid_stairs,prefer_ramps,avoid_uneven_surface,avoid_steep_paths) values('visual impairement',1,1,1,1);

--Users
insert into Users(name,email,profile_id)values('cyc User','cyc@accesspath.com',3);
insert into Users(name,email,profile_id)values('dfc User','dfc@accesspath.com',2);

--Locations
insert into Locations(name,latitude,longitude,location_type) values('College',27.4924,77.6737,'College');
insert into Locations(name,latitude,longitude,location_type) values('Hospital',27.5010,77.6736,'Hospital');

--Accessbility Features
insert into AccessibilityFeatures(location_id,feature_type,status,description) values(1,'ramp','available','stairs available at entrance');
insert into AccessibilityFeatures(location_id,feature_type,status,description) values(2,'stairs','available','ramp available near main entrance');
insert into AccessibilityFeatures(location_id,feature_type,status,description) values(2,'ramp','available','lift is available');



-- Correct the sample accessibility features
UPDATE AccessibilityFeatures
SET description = 'Ramp available at the college entrance'
WHERE location_id = 1 AND feature_type = 'ramp';

UPDATE AccessibilityFeatures
SET description = 'Stairs available near the hospital entrance'
WHERE location_id = 2 AND feature_type = 'stairs';

UPDATE AccessibilityFeatures
SET description = 'Lift available at the hospital'
WHERE location_id = 2 AND feature_type = 'ramp';

-- Sample route connections for DSA testing

INSERT OR IGNORE INTO AccessibilityProfiles
(profile_name, avoid_stairs, prefer_ramps,
 avoid_uneven_surface, avoid_steep_paths)
VALUES ('wheelchair-Friendly', 1, 1, 1, 1);

INSERT OR IGNORE INTO AccessibilityProfiles
(profile_name, avoid_stairs, prefer_ramps,
 avoid_uneven_surface, avoid_steep_paths)
VALUES ('Temporary injury', 1, 1, 0, 1);

INSERT OR IGNORE INTO AccessibilityProfiles
(profile_name, avoid_stairs, prefer_ramps,
 avoid_uneven_surface, avoid_steep_paths)
VALUES ('visual impairement', 1, 1, 1, 1);
