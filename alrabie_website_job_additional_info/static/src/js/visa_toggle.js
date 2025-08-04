/** @odoo-module **/
import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.hrRecruitment = publicWidget.registry.hrRecruitment.extend({
    start() {
        this._super(...arguments);
        this._setupEducationRepeater();
        this._setupEmploymentRepeater();   
        this._toggleVisa();
        // Visa toggle on nationality/residence change
        this.$el.on(
            "change",
            'select[name="nationality_1_id"], select[name="country_residence_id"], select[name="nationality_2_id"]',
            this._toggleVisa.bind(this)
        );
    },

    /**
     * Called by Apply button. Serialize education rows, then proceed.
     */
    _onClickApplyButton(ev) {
        const hasErrors = this._validateEmploymentFields();
        if (hasErrors) {
            ev.preventDefault(); 
            return false;
        }
        this._serializeEducation();
        this._serializeEmployment();
        return this._super(ev);
    },

    _validateEmploymentFields() {
        let hasErrors = false;

        this.$el.find('#employment_repeater [data-index]').each((_, row) => {
            const $r = $(row);
            const requiredSelectors = [
                `[name^="emp_company_"]`,
                `[name^="emp_title_"]`,
                `[name^="emp_start_"]`,
                `[name^="emp_end_"]`,
                `[name^="emp_city_"]`,
                `[name^="emp_country_id_"]`,
            ];

            requiredSelectors.forEach(selector => {
                const $field = $r.find(selector);
                const isEmpty = !$field.val();
                if (isEmpty) {
                    $field.addClass('is-invalid');
                    hasErrors = true;
                } else {
                    $field.removeClass('is-invalid');
                }
            });
        });

        return hasErrors;
    },


    // ——————————————————————————————————————————————
    // Visa toggle logic
    _toggleVisa() {
        const $f    = this.$el;
        const nat1  = $f.find('select[name="nationality_1_id"]').val();
        const nat2  = $f.find('select[name="nationality_2_id"]').val();
        const res   = $f.find('select[name="country_residence_id"]').val();
        const $visa = $f.find('#visa_fields_container');

        const match1 = nat1 && res && nat1 === res;
        const match2 = nat2 && res && nat2 === res;

        if (res && (nat1 || nat2) && !match1 && !match2) {
            $visa.show().find('select, input').attr('required','required');
        } else {
            $visa.hide().find('select, input').removeAttr('required');
        }
    },

    // ——————————————————————————————————————————————
    // Repeatable Education repeater
    _setupEducationRepeater() {
        const $form      = this.$el;
        const $container = $form.find('#education_repeater');
        // Keep the prototype hidden and intact:
        const $prototype = $form.find('#education_prototype');
        let idx = 0;

        // Function to create a new row from the prototype
        const makeRow = (index) => {
            const $row = $prototype.clone();         // clone PROTOTYPE (still has #education_prototype)
            $row.removeAttr('id')                    // remove the id so it won't match again
                .addClass('education-row')           // optional semantic class
                .attr('data-index', index)
                .show();                             // make it visible
            // Rename inputs/selects inside to use the new index
            $row.find('select, input').each((_, inp) => {
                const $inp  = $(inp);
                const base  = $inp.attr('name').replace(/_\d+$/, '');
                $inp.attr('name', `${base}_${index}`)
                    .val('');                        // clear any values
            });

            

            return $row;
        };

        // Create the very first row (index 0)
        $container.empty().append(makeRow(idx));

        // “+ Add Education” button
        $form.find('#add_education').on('click', () => {
            idx += 1;
            $container.append(makeRow(idx));
        });

        // Remove‐row handler
        $container.on('click', '.remove-edu', ev => {
            $(ev.currentTarget).closest('[data-index]').remove();
        });
    },

    _serializeEducation() {
        const rows = [];
        this.$el.find('#education_repeater [data-index]').each((_, row) => {
            const $r = $(row);
            const i  = $r.data('index');
            rows.push({
                level:           $r.find(`[name="edu_level_${i}"]`).val(),
                institution:     $r.find(`[name="edu_inst_${i}"]`).val(),
                field_of_study:  $r.find(`[name="edu_field_${i}"]`).val(),
                graduation_year: $r.find(`[name="edu_year_${i}"]`).val(),
                certifications:  $r.find(`[name="edu_cert_${i}"]`).val(),
            });
        });
        this.$el.find('#education_json').val(JSON.stringify(rows));
    },


    // — Employment History repeater —————————————
    _setupEmploymentRepeater() {
        const $form      = this.$el;
        const $container = $form.find('#employment_repeater');
        const $prototype = $form.find('#employment_prototype');
        let idx = 0;

        const makeRow = (i) => {
            const $row = $prototype.clone().removeAttr('id').attr('data-index', i).show();

            $row.find('.employment-title').text(`Company (${i + 1})`);

            // Rename all inputs
            $row.find('input, textarea, select').each((_, inp) => {
                const $inp = $(inp);
                const base = $inp.attr('name').replace(/_\d+$/, '');
                $inp.attr('name', `${base}_${i}`).val('');
            });

            // Show/hide the remove button
            const $removeBtn = $row.find('.remove-emp');
            console.log("✅ Employment row created:", i, $removeBtn);

            if ($removeBtn.length) {
                if (i === 0) {
                    $removeBtn.remove(); // First row → no remove
                } else {
                    $removeBtn.removeClass('d-none'); // Others → show
                }
            }

            return $row;
        };

        // Clear container and add first row
        $container.empty().append(makeRow(idx));

        // On +Add Employment
        $form.find('#add_employment').on('click', () => {
            idx += 1;
            $container.append(makeRow(idx));
        });

        // On remove button click
        $container.on('click', '.remove-emp', (ev) => {
            $(ev.currentTarget).closest('[data-index]').remove();
        });
    },

    _serializeEmployment() {
        const rows = [];
        this.$el.find('#employment_repeater [data-index]').each((_, row) => {
            const $r = $(row);
            const i  = $r.data('index');
            rows.push({
                company_name:      $r.find(`[name="emp_company_${i}"]`).val(),
                job_title:         $r.find(`[name="emp_title_${i}"]`).val(),
                start_date:        $r.find(`[name="emp_start_${i}"]`).val(),
                end_date:          $r.find(`[name="emp_end_${i}"]`).val(),
                work_city:         $r.find(`[name="emp_city_${i}"]`).val(),
                work_country_id:   $r.find(`[name="emp_country_id_${i}"]`).val(),
                salary:            $r.find(`[name="emp_salary_${i}"]`).val(),
                
            });
        });
        this.$el.find('#employment_json').val(JSON.stringify(rows));
    },
});
