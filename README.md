# FanBlock

FanBlock is a platform that brings local soccer fans together by making it easier to discover places to watch matches, connect with supporters of their favorite clubs, and organize or attend soccer-related gatherings. Users can explore nearby venues showing soccer matches, find local watch parties, and create their own events, whether it is a Champions League night with fellow supporters or a casual meetup with fans of the same club. Beyond helping fans find places to watch soccer, FanBlock aims to build stronger local soccer communities by turning a shared interest in the game into opportunities for real-world connections and shared experiences.

## Installation

The application is planned to be hosted online. Credentials will be provided in the discussion section. If you prefer docker, then follow the instruction below:

### Installation Guide (Docker)

#### Prerequisites
- Docker Desktop installed and running
- Git

#### 1. Clone the Repository
```
git clone (https://github.com/5HUFLE/Project.git)
cd Project
```

#### 2. Create the `.env` File
Create a `.env` file in the project root (the same directory as `docker-compose.yml`) using the format below and fill in your own values:

```env
DJANGO_SECRET_KEY=
DJANGO_DEBUG=
DJANGO_ALLOWED_HOSTS=
POSTGRES_DB=
POSTGRES_USER=
POSTGRES_PASSWORD=
POSTGRES_HOST=
POSTGRES_PORT=
```

#### 3. Build and Start the Containers
```
docker compose up --build -d
```

#### 4. Run Database Migrations
```
docker compose exec web python FanBlock/manage.py migrate
```

#### 5. Load Demo Data (Optional)
```
docker compose exec web python FanBlock/manage.py loaddata FanBlock/full_demo_data.json
```

#### 6. Access the Application
Open `http://localhost:8000` in your browser.

#### Stopping the Containers
To stop the application without deleting your local database data:
```
docker compose down
```

## Getting Started

### Signup tutorial (Optional)

Credentials are provided. You can sign up, but you will be signed up as an unverified user. For a verified user, check the discussion board or send a message.

1. Open the application using its hosted URL.
2. Create an account and sign in.
3. Set up your profile, choose your clubs and the leagues you are interested in.
4. Explore nearby venues and upcoming match-viewing events.
5. RSVP to an event or create your own viewing event.

# License

MIT License

Copyright (c) [2026] [Safal Ghimire]

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## User Stories

1. As a soccer club fan, I want to discover nearby watch parties where I can watch soccer match, so I can be involved with local sports fan club.
   * **Accepted Criteria:**
     * Users can browse available watch parties and see the details.
     * Users can use filters to narrow their search.
     * (Users can leave a review and report) <- unsure to implement this because it might make the project too complex. Report is implemented.

2. As a soccer club fan, I want to discover soccer events where I can connect with local club fans, so I can meet people who share my interest in soccer.
   * **Accepted Criteria:**
     * Users can browse for local events such as fan meetups, pre match gathering before going to a stadium and other.
     * Users can filter events to narrow their search.
     * Users can see how many people are attending the event and RSVP to the event.

3. As an event organizer, I want to create and manage events so I can bring local supporters together to watch events.
   * **Accepted Criteria:**
     * Event Organizers can create and delete events and provide appropriate details such as title, description, locations and other.
     * Event Organizers can view the list of people attending the events.

4. As a local restaurant/bar owner I want to promote my venue, so I increase my revenue and create a sports environment.
   * **Accepted Criteria:**
     * Venue owners can create and delete events.
     * Venue owners can view the list of people attending the events.
     * Venue owners can add description about their venues like services, offers and others.

5. As an administrator I want to review and moderate events, so that I can promote safe soccer community.
   * **Accepted Criteria:**
     * Administrators can view and delete events.
     * Administrators can offboard certain profiles.

## Misuser Stories

1. As a malicious event creator, I want to create fake event, so I can mislead and harass rival fans people.
   * **Accepted Criteria:**
     * Only authenticated/verified users can create events.
     * Event creators must provide complete event information.
     * Users can report suspicious and fake events.

2. As a malicious event creator, I want to spam events, so I can make legitimate events harder to find.
   * **Accepted Criteria:**
     * Users can report suspicious and fake events.
     * Event creators can host only certain number of events each month.
     * Administrators can remove spam and restrict repeat offenders.

3. As a malicious bar owner, I want to create fake events, so I can attract customers through fake listings.
   * **Accepted Criteria:**
     * Venue owners must undergo an approval process before becoming publicly visible.
     * Venue owners must provide sufficient information to establish their association with the venue.
     * Users can report suspicious and fake events posted by the venues.
     * Administrator can offboard venue owners.

Future enhancements may include direct messaging, notifications, additional sports, and more advanced community features.