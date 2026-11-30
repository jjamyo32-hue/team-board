
        </div>
        """, unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown('<span class="cream-marker"></span><div class="sec-title">🗓 세부 일정 관리 (전체 마감일 제외 · 중간 단계별 일정)</div>', unsafe_allow_html=True)

        with st.form(f"sch_add_{selected_id}", clear_on_submit=True):
            sf1, sf2, sf3 = st.columns([4, 2, 1])
            s_name = sf1.text_input("세부 일정명", placeholder="예: 보고서 초안 작성, 발표 대본 작성", label_visibility="collapsed")
            s_day = sf2.date_input("일정 날짜", value=date.today(), label_visibility="collapsed")
            if sf3.form_submit_button("추가", use_container_width=True) and s_name.strip():
                p["schedule"].append({
                    "id": str(uuid.uuid4())[:8],
                    "name": s_name.strip(),
                    "date": s_day.isoformat(),
                    "done": False
                })
                p["schedule"].sort(key=lambda x: x.get("date", "9999-12-31"))
                save_store()
                st.rerun()

        if not p["schedule"]:
            st.caption("등록된 세부 일정이 없습니다. 보고서 초안, 발표 대본 등의 일정을 추가해 보세요.")
        else:
            for idx, s in enumerate(list(p["schedule"])):
                sid = s.get("id", str(idx))
                c1, c2, c3, c4 = st.columns([2, 3.8, 1.2, 1])
                c1.markdown(f"📅 {s.get('date', '')}")
                c2.markdown(f"{s.get('name', '')}")
                s_chk = c3.checkbox("완료", value=bool(s.get("done")), key=f"sch_{selected_id}{sid}{idx}")
                if s_chk != bool(s.get("done")):
                    s["done"] = s_chk
                    save_store()
                    st.rerun()
                if c4.button("삭제", key=f"sdel_{selected_id}{sid}{idx}", use_container_width=True):
                    p["schedule"].pop(idx)
                    save_store()
                    st.rerun()

# === TAB 3: 참고 자료 링크 & 과제 파일 ===
with tab_files:
    col_l, col_r = st.columns(2)

    with col_l:
        with st.container(border=True):
            st.markdown('<span class="cream-marker"></span><div class="sec-title">🔗 참고 자료 링크 보드</div>', unsafe_allow_html=True)
            with st.form(f"lnk_add_{selected_id}", clear_on_submit=True):
                l_t = st.text_input("자료 제목", placeholder="예: 질병관리청 국가건강정보포털")
                l_u = st.text_input("URL", placeholder="https://...")
                if st.form_submit_button("링크 추가"):
                    if l_t.strip() and l_u.strip().startswith(("http://", "https://")):
                        p["links"].append({"id": str(uuid.uuid4())[:8], "title": l_t.strip(), "url": l_u.strip()})
                        save_store()
                        st.rerun()
                    else:
                        st.warning("제목과 `http://` 또는 `https://`로 시작하는 주소를 입력해 주세요.")

            if not p["links"]:
                st.caption("등록된 참고 자료 링크가 없습니다.")
            else:
                for idx, lk in enumerate(list(p["links"])):
                    lid = lk.get("id", str(idx))
                    r1, r2 = st.columns([5, 1])
                    r1.link_button(f"🌐 {lk['title']}", lk["url"], use_container_width=True)
                    if r2.button("삭제", key=f"ldel_{selected_id}{lid}{idx}", use_container_width=True):
                        p["links"].pop(idx)
                        save_store()
                        st.rerun()

    with col_r:
        with st.container(border=True):
            st.markdown('<span class="cream-marker"></span><div class="sec-title">📎 만든 과제 파일 업로드</div>', unsafe_allow_html=True)
            up_file = st.file_uploader("과제물 파일 올리기 (보고서·PPT·PDF·이미지 등)", key=f"up_{selected_id}")

            if up_file is not None:
                saved_names = {f["name"] for f in p["files"]}
                if up_file.name not in saved_names:
                    disk_name = f"{uuid.uuid4().hex[:8]}_{up_file.name}"
                    disk_path = os.path.join(proj_dir, disk_name)
                    with open(disk_path, "wb") as fp:
                        fp.write(up_file.getbuffer())
                    p["files"].append({
                        "id": str(uuid.uuid4())[:8],
                        "name": up_file.name,
                        "path": disk_path
                    })
                    save_store()
                    st.success(f"'{up_file.name}' 파일이 업로드되었습니다.")
                    st.rerun()

            if not p["files"]:
                st.caption("업로드된 과제 파일이 없습니다.")
            else:
                for idx, f_obj in enumerate(list(p["files"])):
                    fid = f_obj.get("id", str(idx))
                    r1, r2 = st.columns([5, 1])
                    if os.path.exists(f_obj["path"]):
                        with open(f_obj["path"], "rb") as bin_fp:
                            r1.download_button(
                                label=f"⬇ {f_obj['name']}",
                                data=bin_fp.read(),
                                file_name=f_obj["name"],
                                key=f"dl_{selected_id}{fid}{idx}",
                                use_container_width=True
                            )
                    else:
                        r1.caption(f"⚠️ 파일 없음: {f_obj['name']}")

                    if r2.button("삭제", key=f"fdel_{selected_id}{fid}{idx}", use_container_width=True):
                        if os.path.exists(f_obj["path"]):
                            os.remove(f_obj["path"])
                        p["files"].pop(idx)
                        save_store()
                        st.rerun()

