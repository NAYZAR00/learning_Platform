package main

import (
	"encoding/json"
	"os"
	"testing"
)

// With PostgreSQL, lesson content must come back from the database exactly
// as it went in.
func TestContentRoundTrip(t *testing.T) {
	loadDotEnv(".env")
	if os.Getenv("TEST_DATABASE_URL") == "" {
		t.Skip("TEST_DATABASE_URL not set")
	}
	pg := testStore(t, "").(*PGStore)
	rm, err := loadRoadmap()
	if err != nil {
		t.Fatal(err)
	}
	chs, err := loadChallenges()
	if err != nil {
		t.Fatal(err)
	}
	// Seed twice: the second run must replace, not duplicate.
	for i := 0; i < 2; i++ {
		if err := pg.SeedContent(rm, chs); err != nil {
			t.Fatal(err)
		}
	}
	rm2, chs2, err := pg.LoadContent()
	if err != nil {
		t.Fatal(err)
	}
	same := func(name string, a, b any) {
		ja, _ := json.Marshal(a)
		jb, _ := json.Marshal(b)
		if string(ja) != string(jb) {
			t.Errorf("%s differs after the database round trip (%d vs %d bytes)", name, len(ja), len(jb))
		}
	}
	same("roadmap", rm, rm2)
	same("challenges", chs, chs2)
	if !rm2.ValidKey("ml-3") || !rm2.ValidKey("apps-L") || !rm2.ValidTrack("mle") {
		t.Error("progress keys or tracks not rebuilt from database content")
	}
}
